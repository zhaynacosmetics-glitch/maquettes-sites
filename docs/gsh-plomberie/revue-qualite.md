# GSH Plomberie — revue qualité

Revue faite par un agent indépendant (il n'a pas construit le site et n'a modifié aucun fichier), à partir du rendu réel dans Chromium (Playwright) : ordinateur 1440×900, iPhone 13 et 360 px.

## Résultat

| Passage | Score | Verdict |
| --- | --- | --- |
| 1er passage | 83/100 | Refusé (seuil 90) |
| 2e passage, après corrections | **90/100** | Accepté de justesse |
| Après le 2e passage | — | 7 des 8 défauts restants corrigés (voir plus bas) |

### Détail du 2e passage

| Critère | Note |
| --- | --- |
| Direction artistique et composition | 18/20 |
| UX/UI et clarté du parcours | 14/15 |
| Identité visuelle et singularité du métier | 13/15 |
| Responsive mobile | 14/15 |
| Conversion et appels à l'action | 9/10 |
| Photos : qualité, pertinence, droits | 8/10 |
| SEO technique | 5/5 |
| Performance | 5/5 |
| Accessibilité | 4/5 |

## Contrôles passés

- `noindex, nofollow, noarchive` sur toutes les pages, `robots.txt` qui bloque tout, en-tête `X-Robots-Tag` prévu.
- Mention « Maquette personnalisée — aperçu non publié » sur les 5 pages.
- Tous les liens internes et ancres fonctionnent ; le seul lien téléphone est `tel:+33751035894`.
- Aucun défilement horizontal à 320, 360, 768 et 1024 px. Aucune erreur dans la console. Contenu visible sans JavaScript.
- Formulaire de démonstration : n'envoie rien et le dit clairement.
- Chaque information affichée correspond à la [fiche de vérification](fiche-verification.md).
- Environ 140 Ko et 5 à 6 requêtes par page. Lighthouse n'était pas installé : mesures faites à la main.

## Corrigé après le 2e passage

1. La goutte animée traversait l'étiquette « POINT D'EAU » : étiquette déplacée.
2. Sur petit écran (360 px), l'étiquette du haut passait sur deux lignes : « Annemasse » masqué sous 400 px.
3. Carte mobile : étiquette Thonon déplacée, points secondaires atténués, renvoi vers la liste des communes.
4. Après envoi du formulaire sur mobile, le message est centré à l'écran.
5. Page contact sur ordinateur : la colonne de gauche reste visible en défilant.
6. Contraste du cuivre sur fond clair renforcé (au-dessus de 4,5:1).
7. Barre d'appel mobile rendue opaque.

## Restant (choix assumé)

- Le logo « GSH » est un simple bloc typographique. Il reste provisoire tant que l'entreprise n'a pas fourni le sien.
- Pas de vraies photos : emplacements réservés et signalés, en attendant l'accord de l'entreprise.

## Captures

Dans `captures/` : premier écran de chaque page en version ordinateur et mobile, plus la page d'accueil complète.
