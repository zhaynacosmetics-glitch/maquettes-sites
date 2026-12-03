# Choix de la stack

**Retenu : Astro 7 (site statique), CSS écrit à la main, polices auto-hébergées (Fontsource), aucune librairie d'animation.**

## Pourquoi

- **Site vitrine de 3 à 4 pages** : il faut un en-tête, un pied de page et des blocs partagés entre pages. Astro le fait avec des composants, sans envoyer de framework au navigateur.
- **Données séparées de la mise en page** : toutes les infos de l'entreprise sont dans un fichier JSON. Pour une nouvelle maquette du même secteur, on change ce fichier (phase E du document de référence).
- **Rapide** : le résultat est du HTML statique. Seuls deux petits scripts (horloge, apparition au défilement) et le message du formulaire de démonstration tournent dans le navigateur.
- **Hébergement simple et gratuit à ce volume** : le dossier `dist/` se dépose tel quel sur Netlify ou Cloudflare Pages. Le fichier `public/_headers` est lu par les deux.
- **Pas de Google Fonts ni de carte Google** : rien n'est chargé depuis des services tiers, donc pas de traceur ni de bandeau cookies nécessaire pour la maquette.

## Écartés

- **Next.js / React** : utile pour une application, trop lourd pour un site vitrine statique.
- **Tailwind** : pratique, mais pousse vers des sites qui se ressemblent ; le CSS propre à chaque secteur est plus facile à différencier.
- **Framer Motion / GSAP** : les animations voulues (flux d'eau dans le schéma, apparition douce) se font en CSS. Elles sont coupées si l'utilisateur demande moins d'animations.
- **Un seul `index.html` par maquette** (montage historique) : possible, mais 4 pages dupliquées à la main deviennent vite ingérables. Astro produit quand même des fichiers HTML simples.

## Versions

Astro 7.4.13 et Fontsource 5.3.0, publiées depuis plus de deux semaines au moment du choix, versions figées dans `package.json`.
