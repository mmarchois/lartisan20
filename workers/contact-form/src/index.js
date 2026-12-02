// Worker du formulaire de contact de lartisan20.fr.
// Il reçoit la demande envoyée par js/contact-form.js, contrôle les champs,
// puis la transmet par e-mail via l'API Resend. Rien n'est stocké ici.

const MAX_BODY_BYTES = 64 * 1024;
const MIN_FILL_MS = 2500; // un humain met plus de temps que ça à remplir le formulaire

const EMAIL_RE = /^[^\s@<>,;"]+@[^\s@<>,;"]+\.[^\s@<>,;"]+$/;
const PHONE_RE = /^[0-9+().\s-]{6,30}$/;

export default {
    async fetch(request, env) {
        const origin = request.headers.get('Origin') || '';
        const allowed = (env.ALLOWED_ORIGINS || '').split(',').map((value) => value.trim()).filter(Boolean);
        const cors = {
            Vary: 'Origin',
            ...(allowed.includes(origin) ? { 'Access-Control-Allow-Origin': origin } : {}),
        };

        if (request.method === 'OPTIONS') {
            return new Response(null, {
                status: 204,
                headers: {
                    ...cors,
                    'Access-Control-Allow-Methods': 'POST, OPTIONS',
                    'Access-Control-Allow-Headers': 'Content-Type',
                    'Access-Control-Max-Age': '86400',
                },
            });
        }
        if (request.method !== 'POST') {
            return json({ ok: false, error: 'method' }, 405, { ...cors, Allow: 'POST, OPTIONS' });
        }
        if (!allowed.includes(origin)) {
            return json({ ok: false, error: 'origin' }, 403, cors);
        }
        if (Number(request.headers.get('Content-Length')) > MAX_BODY_BYTES) {
            return json({ ok: false, error: 'size' }, 413, cors);
        }

        if (env.RATE_LIMITER) {
            const ip = request.headers.get('CF-Connecting-IP') || 'inconnue';
            const { success } = await env.RATE_LIMITER.limit({ key: ip });
            if (!success) return json({ ok: false, error: 'rate' }, 429, cors);
        }

        let form;
        try {
            form = await request.formData();
        } catch {
            return json({ ok: false, error: 'body' }, 400, cors);
        }

        // Champ piège, invisible pour un visiteur : seul un robot le remplit.
        if (line(form.get('website'))) {
            return json({ ok: false, error: 'spam' }, 400, cors);
        }
        const elapsed = Number(form.get('elapsed'));
        if (!Number.isFinite(elapsed) || elapsed < MIN_FILL_MS) {
            return json({ ok: false, error: 'too_fast' }, 400, cors);
        }

        const data = {
            nom: line(form.get('nom')),
            email: line(form.get('email')),
            telephone: line(form.get('telephone')),
            ville: line(form.get('ville')),
            besoin: line(form.get('besoin')),
            message: text(form.get('message')),
        };

        const fields = validate(data);
        if (Object.keys(fields).length) {
            return json({ ok: false, error: 'invalid', fields }, 422, cors);
        }

        if (!env.RESEND_API_KEY || !env.MAIL_TO || !env.MAIL_FROM) {
            console.error('Configuration incomplète : RESEND_API_KEY, MAIL_TO et MAIL_FROM sont requis.');
            return json({ ok: false, error: 'config' }, 500, cors);
        }

        try {
            const sent = await fetch('https://api.resend.com/emails', {
                method: 'POST',
                headers: {
                    Authorization: `Bearer ${env.RESEND_API_KEY}`,
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    from: env.MAIL_FROM,
                    to: [env.MAIL_TO],
                    reply_to: data.email,
                    subject: `Demande de contact : ${data.besoin}, ${data.ville} (${data.nom})`.slice(0, 200),
                    text: body(data),
                }),
            });
            if (!sent.ok) {
                console.error(`Resend a refusé l'envoi (${sent.status}) : ${await sent.text()}`);
                return json({ ok: false, error: 'send' }, 502, cors);
            }
        } catch (error) {
            console.error(`Resend est injoignable : ${error}`);
            return json({ ok: false, error: 'send' }, 502, cors);
        }

        return json({ ok: true }, 200, cors);
    },
};

function validate(data) {
    const fields = {};
    if (data.nom.length < 2 || data.nom.length > 100) fields.nom = 'invalid';
    if (data.email.length > 254 || !EMAIL_RE.test(data.email)) fields.email = 'invalid';
    if (data.telephone && !PHONE_RE.test(data.telephone)) fields.telephone = 'invalid';
    if (data.ville.length < 2 || data.ville.length > 100) fields.ville = 'invalid';
    if (!data.besoin || data.besoin.length > 80) fields.besoin = 'invalid';
    if (data.message.length < 10 || data.message.length > 5000) fields.message = 'invalid';
    return fields;
}

function body(data) {
    return [
        'Nouvelle demande reçue depuis le formulaire de lartisan20.fr.',
        '',
        `Nom : ${data.nom}`,
        `E-mail : ${data.email}`,
        `Téléphone : ${data.telephone || 'non renseigné'}`,
        `Ville ou code postal : ${data.ville}`,
        `Besoin : ${data.besoin}`,
        '',
        'Message :',
        data.message,
        '',
        '--',
        `Répondez à ce mail pour écrire directement à ${data.nom}.`,
    ].join('\n');
}

// Champ sur une ligne : pas de retour à la ligne ni de caractère de contrôle.
function line(value) {
    return typeof value === 'string' ? value.replace(/[\u0000-\u001f\u007f]+/g, ' ').trim() : '';
}

// Champ libre : on garde les retours à la ligne, on retire les autres caractères de contrôle.
function text(value) {
    if (typeof value !== 'string') return '';
    return value.replace(/\r\n?/g, '\n').replace(/[\u0000-\u0008\u000b-\u001f\u007f]+/g, ' ').trim();
}

function json(payload, status, headers) {
    return new Response(JSON.stringify(payload), {
        status,
        headers: { ...headers, 'Content-Type': 'application/json; charset=utf-8' },
    });
}
