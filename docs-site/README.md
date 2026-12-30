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
- `previews/` and `public/dict-previews/`: the sample entries on the
  Dictionaries pages. Do not edit them; see below.
- `public/cat/`: the YomiLens cat drawings.
- `app/globals.css`: styling. The colors are those of the YomiLens Cat and
  YomiLens Cat Night popup themes, and follow the light or dark setting of the
  visitor's device.

Do not change the `id` of a guide. It is the address of the page, and
YomiLens Settings links to it.

## Dictionaries pages

`python3 scripts/build_previews.py` reads the download list of
[yomilens-dictionaries](https://github.com/MarshNg/yomilens-dictionaries) and
makes a page with eight sample entries for every dictionary that is new or
changed. The workflow `dictionary-previews.yml` does this every day, so nothing
has to be done here after a dictionary is published.

- To choose the sample words of a dictionary, edit `WORDS` in that script and
  run it with the dictionary's id.
- `scripts/popup_render.py`, `pinyin.py`, `term_metadata.py` and
  `sample_words.py` are copies from the add-on, and `popup_css.py` takes the
  styles out of its popup. Update them when the popup changes, then run
  `build_previews.py --all`.
- YomiLens Settings shows `/dictionaries/<id>/?view=anki`, the same page without
  the site around it, in a window inside Anki. The id comes from the
  download list.
