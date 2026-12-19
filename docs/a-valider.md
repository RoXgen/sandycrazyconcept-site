# À valider — mentions légales et conditions générales (D-076, 19/12/2026)

Textes écrits par Claude (pas avocat) à partir de ce que le site affichait déjà. Rien n'a été inventé : chaque information inconnue est surlignée en pointillés dorés sur les pages (`<span class="a-completer">`). **Ne pas publier tant que ces champs ne sont pas remplis ou retirés.** `node outils/tester-pages-legales.js` en donne le nombre restant.

## 1. Ce que Sandy (et Sandra) doivent fournir

| Information | Où | Pourquoi |
| --- | --- | --- |
| Statut de Sandy : « EI » (entrepreneur individuel, micro compris) ou forme de société | mentions, CG partie 2 | Obligatoire (LCEN art. 6 ; mention « EI » obligatoire pour un entrepreneur individuel) |
| SIREN/SIRET de Sandy (+ RCS ou RNE s'il y en a un) | mentions, CG 2 | Obligatoire |
| Adresse professionnelle (siège) de Sandy | mentions | Obligatoire. L'hôtel est le lieu des soins, pas forcément son adresse déclarée |
| E-mail de contact | mentions, CG 19 | Obligatoire (LCEN : moyen de contact direct, en plus du téléphone) |
| TVA : numéro, ou « TVA non applicable, article 293 B du CGI » | mentions, CG 7 | Obligatoire |
| Nom, statut et SIREN de Sandra | CG 2 | Elle vend et encaisse pour son compte : le client doit savoir avec qui il contracte |
| **Médiateur de la consommation de Sandy et de celui de Sandra** | mentions, CG 18 | **Obligatoire dès qu'on vend à des particuliers**, même en salon (code conso L. 612-1). Sans médiateur : amende administrative jusqu'à 3 000 € pour une personne physique. Adhésion à prendre auprès d'un médiateur référencé (liste sur economie.gouv.fr, coût variable) |
| Assureur RC professionnelle de chacune | CG 11 | Pas obligatoire sur le site : à remplir ou à retirer |
| Téléphone de l'hébergeur GitHub, Inc. | mentions | Demandé par la LCEN ; je n'ai pas pu le vérifier (sites de GitHub bloqués depuis cette session). Ne pas mettre un numéro trouvé sur un annuaire non officiel |
| Présence du parent pendant le massage d'un enfant (dans la pièce ou sur place) | CG 3 | Règle à confirmer par Sandra |

Hébergeur : GitHub Pages d'après le README (DNS du 22/11/2026 vers GitHub, fichier `CNAME`). Je n'ai pas pu interroger le DNS depuis cette session : à confirmer si le site a changé d'hébergeur.

## 2. Choix faits (PROPOSÉS, à valider par Sandy et Roméo)

- **Une seule page « Conditions générales »** (`conditions-generales.html`, version 1.0 du 19/12/2026, sommaire en 19 parties + formulaire de rétractation) : soins, bons cadeaux, cartes de séances (CGV) et utilisation du site (CGU). Le site n'a ni compte ni paiement en ligne : pas de CGU d'application séparées.
- **Acceptation** : le seul « achat » qui part du site est la commande d'un bon cadeau par SMS. Case non cochée « J'accepte les conditions générales (version 1.0), dont la validité du bon : 1 an » ; sans elle, le bouton SMS ne s'ouvre pas. Le SMS contient « J'accepte les conditions générales de Sérénita, version 1.0 du 19/12/2026 » : Sandy garde ainsi la version acceptée, et la date d'envoi du SMS vaut date d'acceptation. Aucune donnée n'est enregistrée par le site. Pas de « nouvelle acceptation à la connexion » : il n'y a pas de compte.
- **Changer de version** : modifier ensemble `data-version`/`data-date` en tête de `conditions-generales.html`, `VERSION_CG` dans `js/bon.js`, la case d'acceptation dans `index.html` et sa traduction dans `outils/version-anglaise.py` (le test vérifie qu'elles concordent), puis relancer le script anglais.
- **Annulation** (le site disait seulement « prévenir 24 h avant ») : gratuite jusqu'à 24 h ; en dessous, **aucun frais** pour un soin non payé d'avance, mais l'accompagnante peut ensuite demander un **acompte de 30 % au plus** (valeur d'arrhes : perdu par le client qui annule tard, rendu au double si c'est l'accompagnante qui annule). Bon cadeau ou carte : 1er oubli reporté une fois sans frais, au 2e la séance peut être considérée comme utilisée. Empêchement sérieux prévenu dès que possible : report gratuit.
- **Retard** : soin écourté d'autant au prix prévu ; au-delà de 15 min sans nouvelles, traité comme une annulation tardive. Retard de l'accompagnante : durée respectée ou prix réduit.
- **Bon cadeau** : valable **1 an à compter de l'achat** (ce que le site affichait), non remboursable après expiration, prix garanti, cessible, échange contre un autre soin en payant la différence, réédition si perdu, remboursé si le soin ne peut plus être fourni. L'aperçu du site n'est pas un bon.
- **Carte 5 séances (300 €)** : validité **1 an** proposée (rien n'était affiché) ; remboursement à 60 € la séance si l'accompagnante ne peut plus les fournir.
- **Comportement** : soins sans caractère sexuel ; arrêt immédiat et soin dû en cas de geste ou propos déplacé ; refus possible en cas d'alcool ou de stupéfiants. « Le client garde ses sous-vêtements (ou ceux fournis par l'accompagnante) » : à confirmer selon la pratique de Sandy et Sandra.
- **Paiement** : moyens de paiement indiqués par l'accompagnante (espèces, chèque, Wero) ; note remise dès 25 € (obligation légale pour les prestations de services).
- **PlaniGen (Maison Sérénita)** : ses conditions s'appliquent à l'application ; celles-ci au soin ; en cas de différence, la règle la plus favorable au client.
- Sérénita Sport et Sun Mouv' : exclus (conditions du coach qui les assure).
- Liens « Mentions légales · Conditions générales · Confidentialité » en bas des 4 pages (en anglais : liens vers les pages françaises, « in French »). « Confidentialité » pointe vers la partie « Données personnelles et cookies » des mentions légales, dont le texte n'a pas été modifié.
- FAQ « Et si je dois annuler ? » : ajout « ou par SMS » et lien vers les règles.

## 3. Risques à traiter en priorité

1. **Le mot « thérapeutique » partout sur le site** (titre de la page, accueil, pied de page, données Google, « Massage thérapeutique Skin & Soul »). Hors masseur-kinésithérapeute, un massage à visée thérapeutique peut être poursuivi comme exercice illégal de la masso-kinésithérapie (code de la santé publique, L. 4321-1 et L. 4323-4), et les allégations de santé comme pratique commerciale trompeuse. Les CG disent « sans but médical ni thérapeutique » : le reste du site doit dire la même chose. **Recommandé : remplacer « thérapeutique » par « bien-être »** (ex. « Massages & soins bien-être à Gruissan », « Skin & Soul, massage signature »). Non fait ici : c'est un choix de Sandy (textes de la carte et de ses fiches). À voir aussi : « médecine chinoise » (ventouses), « santé intégrative ».
2. **Médiateur de la consommation** non désigné (voir 1).
3. **Données personnelles** : le texte de confidentialité (non modifié, comme demandé) dit « ni formulaire » ; or la commande de bon envoie par SMS le message, l'e-mail et le numéro du client à Sandy ou Sandra, qui notent aussi des informations de santé (données sensibles au sens du RGPD). Il faut une vraie page de confidentialité : qui reçoit quoi, combien de temps c'est gardé, droits du client.
4. **Bons cadeaux** : chaque bon remis doit porter sa date d'achat et sa date de fin de validité (pas encore le cas sur les bons de MUM DEV).

## 4. Ce qu'un avocat doit relire en priorité

1. Partie 5 : bon ou carte « considéré comme utilisé » au 2e rendez-vous non honoré, et acompte à valeur d'arrhes (clauses grises R. 212-2 : indemnité disproportionnée, réciprocité).
2. Parties 8 et 9 : perte du bon ou des séances à l'expiration (1 an), et carte de séances.
3. Partie 10 : rétractation pour les bons et soins réservés à distance (SMS ou téléphone puis virement), et la règle des soins réalisés avant la fin du délai.
4. Partie 6 : soin dû en entier en cas d'arrêt pour comportement déplacé ou d'arrêt sans raison par le client.
5. Partie 11 : formulation de la responsabilité (aucune exclusion, rappel de la faute de la victime) et la partie « site ».
6. Partie 2 : deux professionnelles indépendantes sous un même nom ; pour le duo et le quatre mains, contrat avec « celle qui encaisse ».
