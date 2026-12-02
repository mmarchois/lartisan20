// Formulaire de la page Contact : contrôle les champs puis envoie la demande au Worker Cloudflare
// (workers/contact-form), dont l'adresse est lue dans l'attribut data-endpoint du formulaire.
(() => {
    const form = document.querySelector('[data-contact-form]');
    if (!form) return;

    const MESSAGES = {
        nom: 'Indiquez votre nom.',
        email: 'Indiquez une adresse e-mail valide.',
        telephone: 'Ce numéro ne semble pas valide.',
        ville: 'Indiquez votre ville ou votre code postal.',
        besoin: 'Choisissez le type de besoin.',
        message: 'Décrivez votre besoin en quelques mots.',
    };

    const endpoint = form.dataset.endpoint;
    const submit = form.querySelector('[data-submit]');
    const submitLabel = submit.querySelector('[data-label]');
    const failure = form.querySelector('[data-form-error]');
    const success = document.querySelector('[data-form-success]');
    const fields = Object.keys(MESSAGES).map((name) => form.elements[name]);
    const idleLabel = submitLabel.textContent;
    const loadedAt = Date.now();
    let sending = false;

    const setError = (field, message) => {
        const error = document.getElementById(`${field.id}-error`);
        if (message) field.setAttribute('aria-invalid', 'true');
        else field.removeAttribute('aria-invalid');
        error.textContent = message || '';
        error.hidden = !message;
    };

    const setSending = (state) => {
        sending = state;
        submit.disabled = state;
        submitLabel.textContent = state ? 'Envoi en cours…' : idleLabel;
        if (state) form.setAttribute('aria-busy', 'true');
        else form.removeAttribute('aria-busy');
    };

    // Affiche les erreurs des champs désignés et place le curseur sur le premier.
    const flag = (invalid) => {
        fields.forEach((field) => setError(field, invalid.includes(field) ? MESSAGES[field.name] : ''));
        if (invalid.length) invalid[0].focus();
        return invalid.length > 0;
    };

    fields.forEach((field) => {
        field.addEventListener('input', () => setError(field, ''));
    });

    form.addEventListener('submit', async (event) => {
        event.preventDefault();
        if (sending) return;
        failure.hidden = true;

        fields.forEach((field) => {
            if (field.tagName !== 'SELECT') field.value = field.value.trim();
        });
        if (flag(fields.filter((field) => !field.checkValidity()))) return;

        const data = new FormData(form);
        data.append('elapsed', String(Date.now() - loadedAt));

        setSending(true);
        try {
            const response = await fetch(endpoint, {
                method: 'POST',
                body: data,
                signal: AbortSignal.timeout ? AbortSignal.timeout(20000) : undefined,
            });
            const result = await response.json().catch(() => ({}));

            if (response.ok && result.ok) {
                form.hidden = true;
                success.hidden = false;
                success.focus({ preventScroll: true });
                success.scrollIntoView({ block: 'start' });
                (window.dataLayer = window.dataLayer || []).push({
                    event: 'contact_form_sent',
                    besoin: data.get('besoin'),
                });
                return;
            }
            // Champs refusés par le Worker : mêmes messages que le contrôle fait ici.
            const refused = fields.filter((field) => result.fields && result.fields[field.name]);
            if (!flag(refused)) failure.hidden = false;
        } catch {
            failure.hidden = false;
        } finally {
            setSending(false);
        }
    });

    // Le bouton est désactivé dans le HTML tant que ce script n'est pas chargé.
    submit.disabled = false;
})();
