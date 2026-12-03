# Générateur de maquettes

Un fichier de prospects (JSON ou CSV) donne un site statique : une page par prospect,
à une adresse courte et non devinable (ex. `/ves-k3m9tq2/`), en noindex, prête pour Netlify Drop ou Cloudflare Pages.

## Lancer

    python3 generateur/build.py chemin/vers/prospects.json

Résultat : le dossier `dist/` et le fichier `dist.zip` (à glisser sur https://app.netlify.com/drop).
Aucune dépendance : Python 3 suffit.

## Fichier de prospects

Colonnes : `nom`, `secteur`, `telephone`, `ville`, `code_postal`, `note`, `avis`.
Facultatif : `sous_titre`, `horaires`, `rayon_km`, `ne_pas_contacter` (oui → pas de page).

Un seul fichier de prospects cumulé pour toutes les vagues : chaque publication remplace tout le site, donc on régénère toutes les pages d'un coup (1000 pages en environ 20 s) et on publie par lots d'au moins 50 nouvelles maquettes.

Le générateur ajoute lui-même `chemin` (adresse de la page) et `variante` (1, 2 ou 3),
puis les réécrit dans le fichier : une page garde la même adresse d'une génération à l'autre.

## Pages faites à la main

Chaque publication remplace tout le site. Pour garder une page faite à la main (ex. `gsh-plomberie/index.html`), la mettre dans un dossier `pages-fixes/` à côté du fichier de prospects : elle est recopiée telle quelle dans `dist/`.

## Secteurs

Un fichier par secteur dans `secteurs/` (plombier, electricien, macon, peintre, restaurant,
pizzeria, boulangerie, coiffeur, garage, fleuriste). Pour un nouveau secteur : copier le
fichier le plus proche et changer les textes et les icônes (liste dans `icones.py`).

## Variantes

3 variantes par secteur (couleurs, police, ordre des sections, titre). Elles sont réparties
en tourniquet par secteur et par ville, donc deux plombiers voisins n'ont pas la même page.

## Discrétion

- `<meta name="robots" content="noindex">` sur chaque page, `robots.txt` qui bloque tout,
  en-tête `X-Robots-Tag` (fichier `_headers`, lu par Netlify et Cloudflare Pages).
- La racine du site affiche « Page introuvable » : aucune liste des maquettes.

Le modèle visuel vient du site GSH Plomberie.

Les fichiers de prospects (noms, téléphones) ne sont pas mis dans le dépôt : ils restent dans le dossier du projet. `prospects/exemple-demo.json` est un exemple fictif.
