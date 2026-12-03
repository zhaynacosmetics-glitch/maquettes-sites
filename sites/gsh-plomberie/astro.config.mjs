// Maquette statique : aucune intégration, aucun JavaScript côté client sauf deux petits scripts en ligne.
import { defineConfig } from 'astro/config';

export default defineConfig({
  // Pas d'URL publique tant que Miloud n'a pas choisi l'hébergement.
  trailingSlash: 'ignore',
  build: { format: 'directory' },
  compressHTML: true,
});
