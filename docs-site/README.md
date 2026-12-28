# YomiLens Documentation

Source for the YomiLens user guide published with GitHub Pages at
https://marshng.github.io/Yomilens/.

## Prerequisites

- Node.js `>=22.13.0`

## Local development

```bash
npm install
npm run dev
npm run build
```

Pushing changes to `main` republishes the site through GitHub Actions.

## Where things are

- `app/guides-data.ts`: the text of every guide, in groups. `**bold**` and
  `` `code` `` work in steps and tips.
- `public/guide-gifs/`: one `<name>.gif` per recording and a still picture,
  `<name>.webp`, for lists and for people who turned motion off.
- `public/cat/`: the YomiLens cat drawings.
- `app/globals.css`: styling. The colors are those of the YomiLens Cat and
  YomiLens Cat Night popup themes, and follow the light or dark setting of the
  visitor's device.

Do not change the `id` of a guide. It is the address of the page, and
YomiLens Settings links to it.
