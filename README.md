# Maquettes de sites

Maquettes privées de sites vitrines, préparées pour des entreprises sans site internet.
Chaque maquette est un dossier autonome dans `sites/`. Rien n'est publié depuis ce dépôt tant que l'hébergement n'a pas été choisi.

| Maquette | Dossier | État |
| --- | --- | --- |
| GSH Plomberie (Vétraz-Monthoux / Annemasse) | `sites/gsh-plomberie` | Site de référence, en attente de validation |

## Voir une maquette sur son ordinateur

```bash
cd sites/gsh-plomberie
npm install
npm run dev        # puis ouvrir http://localhost:4321
npm run build      # produit le site statique dans dist/
```

## Règles

- Uniquement des informations vérifiées, avec leur source : voir `docs/<maquette>/fiche-verification.md`.
- Aucune photo d'une entreprise sans son accord.
- Toutes les pages portent `noindex` (balise, `robots.txt` et en-tête `X-Robots-Tag` via `public/_headers`).
  Attention : noindex n'empêche pas une personne qui a le lien d'ouvrir la page.
- Les données de l'entreprise sont séparées de la mise en page : `src/data/entreprise.json` et `src/data/apercu.json`.

Choix techniques : `docs/stack.md`.
