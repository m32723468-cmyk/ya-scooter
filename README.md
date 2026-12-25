# YA.SCOOTER

Identité de marque, site web et lancement Instagram.

| Dossier | Contenu |
|---|---|
| `site/` | Le site web (HTML, CSS, JavaScript, sans build) |
| `logo/` | Logo final en SVG et PNG. `proposition-1/` garde la première piste |
| `instagram/` | Affiche panoramique, trois publications et ordre de publication |
| `presentation/` | Présentation client en PDF |
| `source/` | Scooters détourés et scripts qui ont produit les images |

## Voir le site

Ouvrir `site/index.html` dans un navigateur.

## Modifier les informations

Modèles, chiffres, numéro WhatsApp, email et adresse sont dans `site/js/data.js`. Les valeurs actuelles sont provisoires.

## Mettre en ligne

Envoyer le contenu du dossier `site/` dans `public_html` chez l'hébergeur. Sur Vercel, choisir `site` comme Root Directory.

## GitHub Pages

La branche `gh-pages` contient uniquement le site. Dans Settings > Pages, choisir la branche `gh-pages` et le dossier `/ (root)`.

## Instagram

Publier les fichiers `_GRID` dans cet ordre : 03, 02, 01.

Les scripts de `source/` sont gardés comme référence. Leurs chemins sont ceux de la machine d'origine et doivent être adaptés pour les relancer.
