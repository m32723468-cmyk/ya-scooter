# ya.scooter website

Plain HTML, CSS and JavaScript. No build step and no dependencies: open `index.html`, or upload the folder to any static host.

- `js/data.js`: scooters, figures, gallery, WhatsApp number, email, address. Start here to replace placeholders.
- `js/main.js`: components and interactions.
- `css/styles.css`: brand colours and the 14 degree slant are variables at the top.
- `assets/`: optimised WebP images and the Archivo typeface (SIL Open Font License).

To add a scooter, add an entry to `scooters` in `js/data.js` and save its cut-out as `assets/<id>-800.webp` and `assets/<id>-1500.webp`.
