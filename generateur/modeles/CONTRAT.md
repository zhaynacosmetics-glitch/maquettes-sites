# Modèles sectoriels — contrat

Un fichier `modeles/<secteur>.py` par secteur (nom = clé du secteur : electricien, macon, peintre,
restaurant, pizzeria, boulangerie, coiffeur, garage, fleuriste). Le plombier garde le modèle
historique GSH (build.py → rendre), validé par Miloud.

Le module expose `page(d: dict) -> str` (page HTML complète, un seul fichier, CSS inline,
JS inline minimal, pas de dépendance externe hormis Google Fonts et les photos Unsplash).
Il peut importer `commun` (même dossier) : `e`, `photo`, `tete`, `MENTION`, `script_sms`, `REVEAL_JS`.

## Contenu de d
- nom, prenom (souvent vide), ville, cp, adresse (souvent vide), horaires (souvent vide)
- tel (format +33…, pour href tel: et sms:), tel_aff (« 06 12 34 56 78 »)
- note (« 4,8 » ou "" si inconnue), avis (int, 0 si inconnu)
- rayon (km), villes (liste : la ville puis jusqu'à 15 communes voisines dans le rayon)
- v (0, 1 ou 2) : variante. Les 3 variantes d'un même secteur doivent se distinguer nettement
  (au moins palette + composition du haut de page), deux voisins du même métier ne doivent pas
  recevoir la même page.
- maps (URL Google Maps de recherche)
- photos : liste de [id_unsplash, description] propres au secteur, déjà tournée selon v.
  URL : `photo(id, largeur)`. Toujours un `alt` tiré de la description.

## Règles (document de référence V3 de Miloud, §6, §9, §10, §14)
- Niveau « agence digitale 2026 », pas un template. Identité propre au métier : palette, typographies,
  composition, rythme, iconographie, ton. Interdits : dégradé violet, cartes arrondies partout, hero
  standard centré, mêmes sections et mêmes boutons pour tous les métiers, ressemblance avec le site
  plombier GSH (bleu nuit / cyan / orange, bulles, vague, cartes de services en grille).
- Mobile-first réel. Barre d'action fixe en bas sur mobile adaptée au métier.
- CTA du métier : appel/devis (artisans), réserver/appeler (restaurant), commander/appeler (pizzeria),
  rendez-vous (coiffeur), commander un bouquet (fleuriste), prendre RDV atelier (garage),
  passer commande/horaires (boulangerie).
- NE RIEN INVENTER : pas d'avis rédigés, pas de certifications (RGE, Qualifelec, décennale…), pas de
  prix, pas d'ancienneté, pas de partenaires, pas de plats/produits précis présentés comme la carte
  réelle, pas de chiffres. Avis : seulement note + nombre si d.note est rempli, sinon rien.
  Horaires : afficher d.horaires s'il existe, sinon « Horaires à confirmer — appelez-nous ».
  Pour une carte de restaurant/boulangerie : catégories génériques (« Entrées », « Pains »…) avec la
  mention « La carte complète sera ajoutée avec vos plats », pas de faux plats ni de prix.
- Photos = illustrations (mention dans le pied de page via MENTION). Ne pas les légender comme
  « nos réalisations ».
- `tete(...)` obligatoire (noindex). Pied de page avec MENTION. Formulaire court (nom, téléphone,
  message) branché avec `script_sms(d["tel"], d["nom"])` (form id="demande", un élément data-err).
- Accessibilité : contrastes AA, focus visibles, labels, prefers-reduced-motion respecté.
- Animations discrètes et utiles (révélation au défilement via classe .rv/.in + REVEAL_JS, survols).
- Poids : viser < 60 Ko de HTML par page.

## Tester
    python3 generateur/build.py /chemin/test.json /chemin/sortie
    node generateur/modeles/capture.js /chemin/captures /chemin/sortie/<chemin>/index.html …
(les photos apparaissent en gris « PHOTO » dans ce conteneur : le domaine Unsplash est bloqué ici,
elles s'afficheront en ligne).
