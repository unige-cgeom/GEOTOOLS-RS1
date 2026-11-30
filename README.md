# GEOTOOLS-RS — Télédétection et traitement d’images

Supports du cours **GEOTOOLS-RS (T406034)** du [Certificat complémentaire en géomatique](https://www.unige.ch/cgeom/) de l’Université de Genève.

**Site du cours : <https://unige-cgeom.github.io/GEOTOOLS-RS1/>**

| Contenu | Format source | Sorties |
|---|---|---|
| Cours (4 jours) | `jourN/cours/*.qmd` | diapositives en ligne (reveal.js) + PowerPoint |
| Introductions aux TP | `jourN/tp/intro-*.qmd` | diapositives en ligne + PowerPoint |
| Travaux pratiques | `jourN/tp/tp*.qmd` | page web + PDF + Word |
| Consignes d’examen | `examen/index.qmd` | page web + PDF + Word |

## Travailler localement

1. Installer [Quarto](https://quarto.org/docs/get-started/) (≥ 1.6, testé avec 1.8.26).
2. `quarto preview` pour un aperçu avec rechargement automatique.
3. `quarto render` pour générer tout le site dans `_site/` (non versionné).

Un `git push` sur `main` publie automatiquement le site (GitHub Actions → branche `gh-pages`).

## Layout harmonisé

Le layout de tous les documents est centralisé :

- `_brand.yml` — couleurs UNIGE, police Source Sans 3, logos ;
- `_extensions/geotools/` — formats `geotools-revealjs`, `geotools-pptx`, `geotools-html`, `geotools-typst` (PDF) et `geotools-docx`, avec les modèles PowerPoint et Word.

Le guide détaillé pour mettre à jour le contenu se trouve sur le site : **Ressources → Mettre à jour le cours** (`ressources/contribuer.qmd`).

## Licence

Contenus pédagogiques : CC BY 4.0 · Code : MIT — voir [LICENSE](LICENSE) et `info/license.qmd`.
