---
layout: blog
title: "Un interrupteur sans fil pour piloter un éclairage"
description: "Retour d'expérience après une installation chez une cliente : un luminaire commandé par un interrupteur sans fil, sans phase ni retour lampe dans le pot d'encastrement. Je présente le pack Tyxia 501 de Delta Dore, avec un émetteur à pile derrière l'interrupteur et un récepteur au niveau du luminaire : leur branchement, leur association, leurs limites et ce qui m'a fait choisir cette marque. J'en ai profité pour convertir le luminaire de l'halogène à la LED : il consomme 5 W au lieu de 100."
keywords: "interrupteur sans fil, interrupteur sans fil sans saignée, ajouter un interrupteur sans saignée, commander un luminaire sans fil, Delta Dore Tyxia 501, Tyxia 2600, Tyxia 5610, nanomodule Delta Dore, émetteur à pile pour interrupteur, récepteur d'éclairage radio, interrupteur sans phase ni neutre, rénovation électrique sans saignée, éviter les goulottes, va-et-vient sans fil, radio X3D, pot d'encastrement, domotique Delta Dore, Shelly ou Delta Dore, marque française, remplacer des ampoules halogènes par des LED, ampoule LED GU4 12 V, transformateur LED, électricien Paris petite couronne"
category: "Électricité"
date: 2027-01-05
published: false
image: /images/blog/tyxia/luminaire_allume.webp
excerpt: "Chez une cliente, j'ai installé un luminaire commandé par un interrupteur sans fil, sans saignée ni goulotte. Je vous présente la solution que j'ai choisie, le pack Tyxia 501 de Delta Dore, comment elle se branche et ce qu'il faut savoir avant de l'adopter."
---

J'ai installé chez une cliente un luminaire commandé par un interrupteur sans fil, c'est-à-dire sans aucun fil, ni phase ni retour lampe, dans le pot d'encastrement, ce boîtier encastré dans le mur qui reçoit l'interrupteur. En rénovation, cette solution est particulièrement intéressante : elle évite de creuser une saignée ou de poser une goulotte pour relier l'interrupteur au luminaire. J'ai choisi pour cela la marque Delta Dore et son pack Tyxia 501. Dans ce retour d'expérience, je vous explique pourquoi j'ai retenu cette marque, comment le pack fonctionne, comment il se branche et ce qu'il faut savoir avant de l'adopter.

## Le câble entre l'interrupteur et le luminaire

Pour comprendre l'intérêt du sans-fil, il faut d'abord regarder comment un éclairage est câblé d'habitude. La phase part du tableau et arrive à l'interrupteur. Un autre fil repart ensuite de l'interrupteur vers le luminaire : on l'appelle le retour lampe. Le neutre, lui, va directement du tableau au luminaire. Quand on appuie sur l'interrupteur, on ouvre ou on ferme simplement le passage de la phase.

Il y a donc forcément un câble entre l'interrupteur et le luminaire. Dans du neuf, cela ne pose aucun problème, puisque les gaines sont passées avant la fermeture des cloisons. Dans un logement déjà habité, c'est une autre histoire. On peut creuser une [saignée](/blog/2026/12/08/mes-outils-d-electricien-les-indispensables-sur-un-chantier/) dans le mur, mais il faut ensuite reboucher, enduire et repeindre. On peut aussi poser une [goulotte](/blog/2026/12/01/mes-outils-d-electricien-ce-qu-il-y-a-dans-mon-sac/), plus rapide à installer, mais elle reste visible.

**Le sans-fil supprime tout simplement ce câble.** L'interrupteur n'est plus relié au luminaire par un fil : il lui envoie ses ordres par radio. Il n'y a donc plus rien à faire passer dans le mur entre les deux.

## Pourquoi Delta Dore

Pour cette installation, j'ai choisi [Delta Dore](https://www.deltadore.fr/). J'aime beaucoup cette marque, française qui plus est : elle est installée en Bretagne, à Bonnemain. Elle est connue pour sa fiabilité. Son matériel est certes un peu cher, mais il est haut de gamme et durable.

En avril, j'avais écrit un article pour expliquer [pourquoi j'avais choisi Shelly pour la domotique](/blog/2026/04/07/shelly-domotique-choix/). Cela ne veut pas dire que je pose du Shelly pour tout et n'importe quoi : il existe plusieurs marques et je trouve intéressant de toutes les regarder. **Pour chaque situation, je choisis celle qui convient le mieux.** Delta Dore a l'avantage de couvrir un large éventail d'usages : le pilotage de l'éclairage, des radiateurs, des volets roulants et de bien d'autres équipements. C'est une marque que je vais considérer de plus en plus.

## Le pack Tyxia 501 : un émetteur et un récepteur

Tyxia est le nom de la gamme de petits modules radio de Delta Dore pour l'éclairage et les volets roulants. Le pack Tyxia 501 en réunit deux :

- le **Tyxia 2600** est l'émetteur. Il fonctionne sur pile et se branche sur l'interrupteur ;
- le **Tyxia 5610** est le récepteur. Il est alimenté en 230 V et c'est sur lui que l'on raccorde le luminaire.

Le principe est simple. Quand on actionne l'interrupteur, l'émetteur envoie un ordre par radio. Le récepteur le reçoit et allume ou éteint le luminaire.

Delta Dore parle de nanomodules et le terme est bien choisi. Ils mesurent environ 4 cm sur 3,5, pour 8 mm d'épaisseur côté émetteur et 1,5 cm côté récepteur. **Un nanomodule ne prend pas trop de place et se glisse facilement derrière un interrupteur.**

{% include photo.html src="/images/blog/tyxia/pack_tyxia_501.webp" alt="Récepteur Delta Dore Tyxia 5610 et émetteur Tyxia 2600 posés côte à côte dans le creux d'une main" caption="Le récepteur Tyxia 5610 à gauche, l'émetteur Tyxia 2600 à droite. Les deux nanomodules tiennent dans le creux de la main." %}

Delta Dore présente ce pack comme un moyen de créer un va-et-vient sans fil, c'est-à-dire d'ajouter un deuxième interrupteur à un éclairage qui en a déjà un. Il convient tout aussi bien quand aucun câble ne relie l'interrupteur au luminaire. C'est ce cas de figure que je décris dans la suite.

## Côté interrupteur : un émetteur à pile, sans 230 V

J'ai logé l'émetteur dans le pot d'encastrement, juste derrière l'interrupteur. Il est alimenté par une pile bouton CR2032, qui dure cinq ans en moyenne. **Il n'a donc besoin ni de phase ni de neutre : aucun câble n'arrive dans le pot d'encastrement.** Quand le pot n'existe pas encore, il suffit de percer son emplacement, ce qui n'a rien à voir avec une saignée sur toute la hauteur d'un mur.

Le branchement se résume à deux fils. L'émetteur possède trois bornes, repérées IN1, COM et IN2. COM est la borne commune. IN1 et IN2 sont les deux entrées : la seconde ne sert qu'avec un interrupteur double, pour sa deuxième touche. Pour un interrupteur simple, on utilise donc deux des petits fils fournis dans le pack : l'un part de COM, l'autre de IN1. À l'autre bout, ils se branchent sur les deux bornes de l'interrupteur, celles qui recevraient la phase et le retour lampe dans un câblage classique.

L'interrupteur ne coupe plus la phase : il sert seulement de contact. Quand on le bascule, il relie ou sépare ces deux fils. L'émetteur le détecte et envoie son ordre par radio. Il ne faut surtout pas amener de 230 V sur ces bornes, puisque l'émetteur ne fonctionne que sur sa pile.

{% include photo.html src="/images/blog/tyxia/emetteur_interrupteur.webp" alt="Dos d'un interrupteur tenu dans une main, avec l'émetteur Delta Dore Tyxia 2600 raccordé par deux fils, un vert et un jaune" caption="Au dos de l'interrupteur, l'émetteur Tyxia 2600 et ses deux fils, branchés sur IN1 et COM. Aucun câble d'alimentation n'arrive ici." %}

L'autre avantage, c'est que l'on garde un vrai interrupteur au mur. L'émetteur accepte les interrupteurs comme les boutons poussoirs, qu'ils soient simples ou doubles. On peut donc poser le même modèle que dans le reste du logement : une fois en place, rien ne distingue cet interrupteur des autres. Par défaut, l'émetteur est réglé pour un interrupteur. Avec un bouton poussoir, il faut changer son mode de fonctionnement en suivant la notice.

{% include photo.html src="/images/blog/tyxia/interrupteur_pose.webp" alt="Plaque à deux postes sur un mur en crépi, avec un interrupteur simple en haut et un interrupteur double en bas" caption="Une fois posé, l'interrupteur sans fil est celui du haut. Il partage sa plaque avec l'interrupteur double du dessous." %}

Cet interrupteur a tout de même une particularité que je trouve amusante : comme il est sans fil, il fonctionne en volant. C'est le terme qu'on emploie sur les chantiers pour un appareil qui n'est fixé nulle part. Une fois l'émetteur associé au récepteur, on peut tenir l'interrupteur dans la main au milieu de la pièce, avec le nanomodule qui pend au bout de ses deux fils : le luminaire s'allume quand même. C'est déroutant la première fois, parce qu'on s'attend à ce qu'un interrupteur sorti du mur ne commande plus rien. C'est aussi bien pratique, puisqu'on peut tout essayer avant de le fixer dans son pot.

{% include photo.html src="/images/blog/tyxia/interrupteur_en_volant.webp" alt="Interrupteur tenu dans une main, vu de face, avec l'émetteur Tyxia 2600 qui dépasse au bout de ses deux fils" caption="L'interrupteur en volant : il n'est relié qu'à son émetteur, par deux fils." %}

## Côté luminaire : un récepteur alimenté en permanence

Le récepteur, lui, a besoin d'une alimentation permanente, avec la phase et le neutre, puisqu'il doit rester à l'écoute de l'émetteur. C'est lui qui joue désormais le rôle de l'interrupteur. Quand il reçoit l'ordre radio, il laisse passer le courant vers le luminaire ou il le coupe.

Son raccordement tient en quatre bornes :

- la **phase** sur la borne 1, repérée L ;
- le **neutre** sur la borne 2, repérée N ;
- le **neutre du luminaire** sur la borne 3 ;
- le **retour lampe** sur la borne 4. C'est la sortie que le récepteur alimente ou coupe.

Les deux premières bornes alimentent donc le récepteur et les deux suivantes le luminaire. Elles acceptent des fils de 0,75 à 1,5 mm², ce qui correspond à la section d'un circuit d'éclairage. Il faut dénuder les fils sur 8 mm : le boîtier porte un petit gabarit pour le vérifier. Le fil de terre ne passe pas par le récepteur : il va directement au luminaire, comme dans un câblage classique.

Où placer ce récepteur ? Cela dépend de votre configuration. On peut l'installer au niveau du point lumineux ou dans une boîte de dérivation, là où la phase et le neutre sont disponibles. Chez ma cliente, je l'ai placé au niveau du luminaire. **C'est le point à vérifier avant de se lancer : le sans-fil supprime le câble vers l'interrupteur, pas l'alimentation du luminaire.**

Ce récepteur est prévu pour allumer et éteindre un éclairage, pas pour en faire varier l'intensité. D'après la notice, il supporte jusqu'à 100 W d'ampoules LED ou 200 W d'halogène, ce qui couvre largement un plafonnier ou quelques spots. En veille, il consomme 0,06 W, autant dire presque rien.

{% include photo.html src="/images/blog/tyxia/recepteur_luminaire.webp" alt="Récepteur Delta Dore Tyxia 5610 raccordé au niveau du point lumineux, avec la phase, le neutre et les fils du luminaire" caption="Le récepteur Tyxia 5610 au niveau du luminaire : la phase et le neutre d'un côté, le luminaire de l'autre." %}

## La mise en service : associer les deux modules

Comme pour toute intervention sur une installation électrique, on commence par couper le courant au tableau et par vérifier l'absence de tension. On raccorde ensuite le récepteur et l'émetteur, puis on remet le courant. À ce stade, rien ne se passe encore quand on appuie sur l'interrupteur. Les deux modules ne se connaissent pas : il faut les associer.

L'opération ne prend que quelques secondes. On appuie trois secondes sur la touche du récepteur, jusqu'à ce que son voyant se mette à clignoter. On appuie ensuite trois secondes sur la touche de l'émetteur. Quand le voyant du récepteur cesse de clignoter, l'association est faite et l'interrupteur commande le luminaire.

Il y a un point de vigilance à cette étape : le récepteur est sous tension pendant l'association. **La notice demande d'utiliser un outil isolé pour appuyer sur sa touche et ce n'est pas une précaution de principe.** Pour le reste des réglages, je vous renvoie à la notice de Delta Dore, qui fait référence.
## Les limites à connaître

Cette solution a aussi ses contraintes et je préfère les donner clairement :

- **une pile à remplacer** : elle dure cinq ans en moyenne et le fabricant annonce jusqu'à huit ans selon l'usage. Il faudra de toute façon démonter l'interrupteur un jour pour la changer ;
- **une portée radio** : elle est donnée pour 100 m en champ libre, donc sans obstacle. Les murs et les planchers la réduisent. Delta Dore recommande aussi d'éviter la proximité des grosses masses métalliques et du tableau électrique ;
- **pas de variation** : le récepteur du pack ne fait qu'allumer et éteindre ;
- **une puissance limitée** : le récepteur supporte 100 W d'éclairage LED au total. Une ampoule LED consomme généralement autour de 5 W, on peut donc en raccorder une vingtaine sur le même récepteur. Cela ne fonctionnerait pas, par exemple, dans une grande pièce où une trentaine de spots sont commandés par le même interrupteur.

Aucune de ces limites n'est bloquante dans un logement, à condition de les connaître avant de choisir.

## Un deuxième interrupteur sans plus de travaux

Le système a un dernier atout : un même récepteur accepte jusqu'à seize émetteurs. Pour commander le luminaire depuis un autre endroit de la pièce, il suffit donc d'ajouter un second Tyxia 2600 derrière un autre interrupteur et de l'associer au récepteur. On obtient l'équivalent d'un va-et-vient, toujours sans tirer de câble. C'est pratique dans un couloir, dans une chambre ou dans une pièce à deux entrées.

## De 100 W à 5 W : le luminaire a été transformé en LED

Ce chantier ne s'est pas arrêté à l'interrupteur. Le luminaire de ma cliente était équipé de cinq ampoules halogènes de 20 W chacune, soit 100 W au total. Comme il consommait beaucoup, elle ne l'allumait que très rarement. Je lui ai donc proposé de le transformer en LED.

J'ai remplacé les cinq ampoules par des LED GU4 en 12 V, qui consomment 1 W chacune. J'ai également changé le transformateur, parce que celui d'origine était prévu pour de l'halogène. Avec une puissance aussi faible, il faut un transformateur conçu pour la LED.

**C'est un gain assez important, sur la consommation comme sur la durée de vie.** Le luminaire consomme maintenant 5 W au lieu de 100, soit vingt fois moins. Les ampoules dureront aussi bien plus longtemps : une halogène est généralement donnée pour 2 000 heures environ, une LED pour 15 000 heures ou plus. Ma cliente n'a donc plus de raison de le laisser éteint.

## Ce que j'en retiens

L'interrupteur sans fil ne remplace pas le câblage classique. Dans une installation neuve ou quand les murs sont déjà ouverts, tirer un câble reste la solution la plus logique. **En rénovation, en revanche, il évite d'ouvrir un mur ou de poser une goulotte pour un seul point de commande.** On garde ses murs intacts, le chantier est plus court et l'interrupteur se place là où il est vraiment pratique. C'est dans ce cadre que je trouve ce système particulièrement intéressant.

---

*Pour découvrir mes chantiers, retrouvez-moi sur [LinkedIn]({{ site.linkedin }}) et [Instagram]({{ site.instagram }}). Vous voulez ajouter un interrupteur ou un luminaire sans ouvrir vos murs, à Paris ou en petite couronne ? [Contactez-moi](https://www.lartisan20.fr/contact/).*
