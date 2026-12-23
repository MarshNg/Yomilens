<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
    <img src="assets/banner-light.png" alt="YomiLens, popup dictionary for Anki: a black cat with a magnifying glass" width="640">
  </picture>
</p>

# YomiLens

**YomiLens** is an Anki add-on that opens a fast popup dictionary while you review. It reads Yomitan/Yomichan dictionaries and finds the dictionary form of words in many languages.

## <a id="install"></a><img src="assets/cat/saved.png" height="56" alt="" align="center"> Install

Get YomiLens from [AnkiWeb](https://ankiweb.net/shared/info/1807906393) (add-on code `1807906393`), then restart Anki.

## <a id="features"></a><img src="assets/cat/idle.png" height="56" alt="" align="center"> Features

Hover a word on your card while holding Shift, or select it and press your trigger key. What the popup shows depends on the dictionaries you install.

The screenshots come from the next version of YomiLens. Anything marked *Next version* is not in the released add-on yet.

### <a id="japanese"></a><img src="assets/cat/found.png" height="48" alt="" align="center"> Japanese

<table>
<tr>
<td width="50%" valign="top"><img src="assets/screenshots/features/ja-lookup.png" alt="Popup for 食べる opened from 食べられなかった"><br><b>Finds the dictionary form</b><br>食べられなかった opens 食べる, with pitch accent. <i>Next version:</i> whether you already know the word.</td>
<td width="50%" valign="top"><img src="assets/screenshots/features/ja-kanji.png" alt="Kanji tab for 薬"><br><b>Kanji tab</b><br>Readings, meanings, and other kanji details. <i>Next version:</i> stroke order, components, and words that use the kanji.</td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top"><img src="assets/screenshots/features/ja-examples.png" alt="Example sentences from the user's own cards"><br><b>Sentences from your own cards</b><br>See where you have met the word before, in any conjugated form.<br><i>Next version</i></td>
<td width="50%" valign="top"><img src="assets/screenshots/features/ja-write.png" alt="Writing tab for 勉強"><br><b>Writing tab</b><br>Open the characters of a word to watch and practise writing them.</td>
</tr>
</table>

### <a id="kanji-tab"></a><img src="assets/cat/learned.png" height="48" alt="" align="center"> Kanji Tab

<table>
<tr>
<td width="50%" valign="top"><img src="assets/screenshots/features/kanji-tree.png" alt="Kanji tab for 箱 with its parts shown as a tree"><br><b>See how a kanji is built</b><br>箱 is split into its parts, down to the smallest ones, next to its stroke order.<br><i>Next version</i></td>
<td width="50%" valign="top"><img src="assets/screenshots/features/kanji-component.png" alt="The part 雨 of 電 selected, with its meaning"><br><b>Click any part</b><br>Read what it means and how it is read, without leaving the kanji.<br><i>Next version</i></td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top"><img src="assets/screenshots/features/kanji-words.png" alt="Words that use 車, with readings and meanings"><br><b>Words that use the kanji</b><br>Open the list for readings and meanings. Some kanji also have a picture of the radical.<br><i>Next version</i></td>
<td width="50%" valign="top"><img src="assets/screenshots/features/kanji-practice.png" alt="Stroke animation for 飲 inside the Kanji tab"><br><b>Practise the strokes</b><br>Press the pencil to watch each stroke or write the kanji yourself.<br><i>Next version</i></td>
</tr>
</table>

### <a id="word-forms-in-many-languages"></a><img src="assets/cat/searching.png" height="48" alt="" align="center"> Word Forms in Many Languages

Look up a word as it is written on your card. YomiLens knows the inflection rules of the language and opens the dictionary form.

<img src="assets/screenshots/features/word-forms.png" alt="Inflected words in Japanese, Korean, German, Spanish, French and Russian opening their dictionary forms">

| Language | On the card | Dictionary form |
|---|---|---|
| Japanese | 読ませられた | 読む |
| Korean | 추워서 | 춥다 (*Next version*) |
| German | gesprochen | sprechen (*Next version*) |
| Spanish | haciendo | hacer |
| French | finissons | finir |
| Russian | говорил | говорить |
| English | went | go |

There are rules for Arabic and several other languages too. *Next version:* irregular forms in Korean, German, and Russian are found more often.

### <a id="google-images-and-youglish"></a><img src="assets/cat/listening.png" height="48" alt="" align="center"> Google Images and YouGlish

<table>
<tr>
<td width="50%" valign="top"><img src="assets/screenshots/features/web-google-images.jpg" alt="Google Images results for 論文 in a window inside Anki"><br><b>Google Images</b><br>See what a word looks like, in a window inside Anki.</td>
<td width="50%" valign="top"><img src="assets/screenshots/features/web-youglish.jpg" alt="YouGlish clip for 論文 in a window inside Anki"><br><b>YouGlish</b><br>Hear the word in real videos, with the sentence shown below.</td>
</tr>
</table>

### <a id="medicine"></a><img src="assets/cat/medicine.png" height="48" alt="" align="center"> Medicine

<table>
<tr>
<td width="50%" valign="top"><img src="assets/screenshots/features/med-femur.png" alt="Illustrated medical entry for femur"><br><b>Illustrated definitions</b><br>Medical terms on your cards are underlined, and many entries have pictures.<br><i>Next version</i></td>
<td width="50%" valign="top"><img src="assets/screenshots/features/med-symptom.png" alt="Signs and symptoms entry for tachycardia"><br><b>Signs and symptoms</b><br>Plain-language names, Chinese and Japanese terms, and links to related findings.</td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top"><img src="assets/screenshots/features/med-pneumonia.png" alt="MedlinePlus entry for pneumonia"><br><b>Health topics</b><br>Easy-to-read explanations from MedlinePlus.</td>
<td width="50%" valign="top"><img src="assets/screenshots/features/nested.png" alt="A second popup for lungs on top of the pneumonia popup"><br><b>Popups inside popups</b><br>Look up a word inside a definition without losing your place.</td>
</tr>
</table>

### <a id="chinese-korean-and-tarot"></a><img src="assets/cat/tarot.png" height="48" alt="" align="center"> Chinese, Korean, and Tarot

<table>
<tr>
<td width="50%" valign="top"><img src="assets/screenshots/features/zh-word.png" alt="Popup for 学习 with HSK and TOCFL levels"><br><b>Chinese</b><br>Tone colours, HSK, TOCFL and TBCL levels, word frequency, and underlined idioms.<br><i>Next version</i></td>
<td width="50%" valign="top"><img src="assets/screenshots/features/ko-word.png" alt="Popup for 배우다 opened from 배우고"><br><b>Korean</b><br>Conjugated forms open the dictionary form.</td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top"><img src="assets/screenshots/features/tarot.png" alt="Tarot entry for The Hermit"><br><b>Tarot</b><br>Card pictures with meanings.<br><i>Next version</i></td>
</tr>
</table>

### <a id="sidebar-wikipedia-and-word-status"></a><img src="assets/cat/reading.png" height="48" alt="" align="center"> Sidebar, Wikipedia, and Word Status

<table>
<tr>
<td width="50%" valign="top"><img src="assets/screenshots/features/sidebar.png" alt="Lookup sidebar with a Japanese sentence split into words"><br><b>Lookup sidebar</b><br>Paste a sentence and click any word, without covering your card.<br><i>Next version</i></td>
<td width="50%" valign="top"><img src="assets/screenshots/features/wiki.png" alt="Wikipedia article on the femur inside the popup"><br><b>Wikipedia in the popup</b><br>Read the article without leaving Anki.<br><i>Next version</i></td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top"><img src="assets/screenshots/features/set-words.png" alt="Words and Chinese page in Settings"><br><b>Word status and underlines</b><br>Choose when a word counts as known, and which terms are underlined on your cards.<br><i>Next version</i></td>
<td width="50%" valign="top"><img src="assets/screenshots/features/set-dictionaries.png" alt="Dictionaries page in Settings"><br><b>Download dictionaries in Settings</b><br>Install the dictionaries listed below with one click.</td>
</tr>
</table>

### <a id="themes"></a><img src="assets/cat/sleeping.png" height="36" alt="" align="center"> Themes

<img src="assets/screenshots/features/themes.png" alt="Six of the popup themes, light and dark">

### <a id="more"></a><img src="assets/cat/idle.png" height="48" alt="" align="center"> More

- Import any Yomitan/Yomichan dictionary ZIP, including tables, pictures, and right-to-left text
- Hear words with Google audio
- Add and edit your own entries
- Choose the trigger: plain selection, Shift, Ctrl, Opt, or Cmd

[Feature guides](https://marshng.github.io/Yomilens/) show each setting step by step.

## <a id="available-dictionaries"></a><img src="assets/cat/reading.png" height="56" alt="" align="center"> Available Dictionaries

The files are kept in [yomilens-dictionaries](https://github.com/MarshNg/yomilens-dictionaries), and YomiLens downloads them from there.

| File | Language | Description |
|---|---|---|
| [`cedict-en.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/layout-v1.0) (in Releases) | Chinese -> English | CC-CEDICT Chinese-English dictionary |
| [`cedict-fr.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/layout-v1.0) (in Releases) | Chinese -> French | CFDICT Chinese-French dictionary |
| [`cedict-vi.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/layout-v1.0) (in Releases) | Chinese -> Vietnamese | CVDICT Chinese-Vietnamese dictionary |
| [`HanViet.Final.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/layout-v1.0) (in Releases) | Chinese -> Vietnamese | Han-Viet dictionary package |
| [`moe-concised.zip`, `moe-revised.zip`, `moe-idioms.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/moe-v1.0) (in Releases) | Chinese -> Chinese | Dictionaries of the Ministry of Education, Taiwan |
| [`english-wordnet.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/english-v1.3) (in Releases) | English -> English | WordNet meanings, examples, synonyms, and IPA |
| [`english-dictionary.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/english-v1.3) (in Releases) | English -> English | Definitions written by AI for 466k words, and IPA |
| [`english-chinese-wiktionary.zip`, `english-chinese-wordnet.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/english-v1.3) (in Releases) | English -> Chinese | Traditional and Simplified Chinese with pinyin |
| [`english-vietnamese.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/en-vi-v1.0) (in Releases) | English -> Vietnamese | Vietnamese meanings, IPA, examples, and idioms |
| `jitendex.zip` | Japanese -> English | Jitendex Japanese-English dictionary |
| [`JMdict_english.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/layout-v1.0) (in Releases) | Japanese -> English | JMdict Japanese-English dictionary |
| `JMnedict.zip` | Japanese names | JMnedict proper-name dictionary |
| `KANJIDIC_english.zip` | Japanese kanji | KANJIDIC kanji readings and English meanings |
| `KANJIDIC_french.zip` | Japanese kanji | KANJIDIC kanji readings and French meanings |
| `KANJIDIC_vietnamese.zip` | Japanese kanji | Hán-Việt readings and Vietnamese meanings from KanjiDictVN |
| `kanjium_pitch_accents.zip` | Japanese pitch accent | Kanjium pitch accent metadata for Japanese terms |
| [`krdict-ko-vi.zip`, `krdict-ko-en.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/layout-v1.0) (in Releases) | Korean -> Vietnamese, English | Korean learners' dictionary with examples and levels |
| [`wiktionary-*-en.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/layout-v1.0) (in Releases) | French, German, Spanish, Russian, Italian, Portuguese, Thai, Indonesian -> English | Wiktionary dictionaries |
| [`wiktionary-fr-vi.zip`, `wiktionary-ru-vi.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/layout-v1.0) (in Releases) | French, Russian -> Vietnamese | Short entries from Vietnamese Wiktionary |
| [`krdict-ko-fr.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/more-v1.0) (in Releases) | Korean -> French | Korean learners' dictionary with examples and levels |
| [`krdict-ko-zh-cn.zip`, `krdict-ko-zh-tw.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/cjk-v1.0) (in Releases) | Korean -> Chinese (Simplified, Traditional) | Korean learners' dictionary with examples and levels |
| [`ja-zh-wordnet-cn.zip`, `ja-zh-wordnet-tw.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/cjk-v1.0) (in Releases) | Japanese -> Chinese (Simplified, Traditional) | Chinese for each meaning, matched automatically through WordNet |
| [`wiktionary-ja-zh-cn.zip`, `wiktionary-ja-zh-tw.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/cjk-v1.0) (in Releases) | Japanese -> Chinese (Simplified, Traditional) | Chinese Wiktionary entries, some with examples |
| [`wiktionary-zh-fr.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/more-v1.0) (in Releases) | Chinese -> French | French Wiktionary entries with pinyin |
| [`wiktionary-vi-vi.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/more-v1.0) (in Releases) | Vietnamese -> Vietnamese | Vietnamese Wiktionary with examples, synonyms, and origins |
| [`vietnamese-fvdp.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/vietnamese-v1.0) (in Releases) | Vietnamese -> Vietnamese | Hồ Ngọc Đức's dictionary with examples, people, and places |
| [`vietnamese-english-fvdp.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/vietnamese-v1.0) (in Releases) | Vietnamese -> English | Hồ Ngọc Đức's dictionary with examples |
| [`vnedict-vi-en.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/vietnamese-v1.0) (in Releases) | Vietnamese -> English | VNEDICT, short modern English meanings |

### <a id="medicine-1"></a><img src="assets/cat/medicine.png" height="48" alt="" align="center"> Medicine

| File | Language | Description |
|---|---|---|
| [`medical-en-illustrated.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/medical-v1.0) (in Releases) | English -> English | Illustrated medical dictionary with definitions and pictures |
| [`hpo-symptoms.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/medical-v1.3) (in Releases) | English, Simplified Chinese, Japanese -> English | Signs and symptoms with definitions and plain-language names |
| [`medlineplus-en.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/medical-v1.3) (in Releases) | English -> English | Health topics explained in easy English |
| [`medical-vi.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/medical-v1.1) (in Releases) | Vietnamese, English -> Vietnamese | Vietnamese medical dictionary with pictures |
| [`medical-en-zhtw.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/medical-v1.1) (in Releases) | English <-> Traditional Chinese | Official Taiwanese medical, anatomy and pharmacy terms |
| [`icd10-zhtw-en.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/medical-v1.2) (in Releases) | Traditional Chinese <-> English | Official Taiwanese ICD-10-CM disease names |
| [`tfda-medicines.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/layout-v1.0) (in Releases) | Chinese, English -> Chinese | Medicines licensed in Taiwan |

### <a id="tarot"></a><img src="assets/cat/tarot.png" height="48" alt="" align="center"> Tarot

| File | Language | Description |
|---|---|---|
| [`tarot-vietnamese.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/tarot-v1.0) (in Releases) | Vietnamese, English, Chinese -> Vietnamese | 78 cards with pictures, meanings, picture details, symbols and spreads |
| [`tarot-english.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/tarot-v1.0) (in Releases) | English -> English | The same in English, with the original words of Waite and Book T on each card |

## <a id="how-to-use"></a><img src="assets/cat/learned.png" height="56" alt="" align="center"> How to Use

### From YomiLens

1. Open Anki.
2. Go to **Tools -> YomiLens Settings**.
3. Open the **Dictionaries** tab.
4. Choose a dictionary and click **Download**.
5. Enable the language you want in the **General** tab.
6. Review a card, select a word, and the popup will look it up.

### Manual Import

You can also download any ZIP file from [yomilens-dictionaries](https://github.com/MarshNg/yomilens-dictionaries) and import it manually:

1. Open **Tools -> YomiLens Settings**.
2. Go to **Dictionaries**.
3. Click **Import ZIP**.
4. Select the downloaded dictionary ZIP.

If an older imported dictionary looks broken after an update, remove it and download or import it again.

## <a id="credits-and-licenses"></a><img src="assets/cat/saved.png" height="56" alt="" align="center"> Credits and Licenses

These packages are built from open dictionary projects and community-maintained datasets. Please preserve the original credits and licenses when redistributing.

### Chinese Dictionaries

- **CC-CEDICT Chinese-English**: CC-CEDICT / MDBG contributors, licensed under CC BY-SA 4.0.
- **CFDICT Chinese-French**: CFDICT / Chine Informations, licensed under CC BY-SA 3.0.
- **CVDICT Chinese-Vietnamese**: CVDICT / Phong Phan, licensed under CC BY-SA 4.0.
- 18 dictionaries, JMdict and CC-CEDICT among them, have layout and text repairs made for YomiLens; see [LICENSES/layout-changes.md](https://github.com/MarshNg/yomilens-dictionaries/blob/main/LICENSES/layout-changes.md).
- Chinese EN/VI/FR source data was prepared from the LingLook dictionary data project.

### Japanese Dictionaries

- **JMdict**, **JMnedict**, and **KANJIDIC** are maintained by the Electronic Dictionary Research and Development Group (EDRDG) and used under the EDRDG license.
- Yomitan-ready JMdict/JMnedict/KANJIDIC packages are from the Yomidevs dictionary build projects and conversion tooling.
- **Jitendex** is based on JMdict/EDRDG data and distributed by the Jitendex project (© Stephen Kraus) under CC BY-SA 4.0. Example sentences are from [Tatoeba](https://tatoeba.org/) (CC BY 2.0 FR).
- **KANJIDIC Vietnamese** is distributed by [KanjiDictVN](https://github.com/trungnt2910/KanjiDictVN). Its generator is MIT-licensed; the package credits KANJIDIC/EDRDG and Vietnamese readings and meanings from [Từ điển Hán Nôm](https://hvdic.thivien.net/).
- **Kanjium Pitch Accents** is generated by toasted-nutbread from Kanjium data and is distributed under CC BY-SA 4.0. The pitch accent notation and other additions were provided by Uros O. through the [Kanjium database](https://github.com/mifunetoshiro/kanjium). The Yomitan package generator is available at [toasted-nutbread/yomichan-pitch-accent-dictionary](https://github.com/toasted-nutbread/yomichan-pitch-accent-dictionary).

### Why JPDB Frequency Is Not Mirrored Here

The upstream JPDB v2.2 package is publicly downloadable, but neither the package repository nor the scraped JPDB dataset currently states a redistribution license. YomiLens therefore does not mirror that ZIP. Users may still import a copy obtained from its upstream source manually with **Import ZIP**.

### English Dictionaries

- **English (WordNet)** uses Open English WordNet (CC BY 4.0) with pronunciation from ipa-dict (MIT); see [LICENSES/english.md](https://github.com/MarshNg/yomilens-dictionaries/blob/main/LICENSES/english.md).
- **English Dictionary (EN->EN)** uses MongoDB english-words-definitions (Apache 2.0; the definitions were written by an AI model) with pronunciation from ipa-dict (MIT); see [LICENSES/english.md](https://github.com/MarshNg/yomilens-dictionaries/blob/main/LICENSES/english.md).
- **English–Chinese (Wiktionary)** uses Chinese translations from Wiktionary, and **English–Chinese (WordNet)** uses Chinese Open Wordnet and WordNet 3.0. Both have pinyin from CC-CEDICT; see [LICENSES/english-chinese.md](https://github.com/MarshNg/yomilens-dictionaries/blob/main/LICENSES/english-chinese.md).
- **Japanese–Chinese (WordNet)** uses Japanese WordNet, Chinese Open Wordnet, CC-CEDICT and JMdict, and **Japanese–Chinese (Wiktionary)** uses Chinese Wiktionary; see [LICENSES/japanese-chinese.md](https://github.com/MarshNg/yomilens-dictionaries/blob/main/LICENSES/japanese-chinese.md).
- **English-Vietnamese Dictionary (EN->VI)** uses data from the Free Vietnamese Dictionary Project by Ho Ngoc Duc (GPL v2); see [LICENSES/en-vi.md](https://github.com/MarshNg/yomilens-dictionaries/blob/main/LICENSES/en-vi.md).
- **Từ điển tiếng Việt (Hồ Ngọc Đức)** and **Vietnamese–English Dictionary (Hồ Ngọc Đức)** use data from the Free Vietnamese Dictionary Project (GPL v2 or later); see [LICENSES/vietnamese.md](https://github.com/MarshNg/yomilens-dictionaries/blob/main/LICENSES/vietnamese.md).
- **VNEDICT Vietnamese–English** is by [Paul Denisowski](http://www.denisowski.org/Vietnamese/vnedict_readme.htm), licensed under CC BY 3.0; see [LICENSES/vietnamese.md](https://github.com/MarshNg/yomilens-dictionaries/blob/main/LICENSES/vietnamese.md).
- **Illustrated Medical Dictionary (EN)** uses definitions from MeSH 2027, courtesy of the U.S. National Library of Medicine, and pictures from Wikimedia Commons. Every picture keeps its own free licence; see [LICENSES/medical-en-illustrated.md](https://github.com/MarshNg/yomilens-dictionaries/blob/main/LICENSES/medical-en-illustrated.md).
- **Medical Terms English–Traditional Chinese** uses open data from the National Academy for Educational Research, Taiwan; see [LICENSES/medical-en-zhtw.md](https://github.com/MarshNg/yomilens-dictionaries/blob/main/LICENSES/medical-en-zhtw.md).
- **Từ điển y khoa tiếng Việt** uses Vietnamese Wikipedia (CC BY-SA 4.0), Wikidata, MeSH 2027 and Wikimedia Commons; see [LICENSES/medical-vi.md](https://github.com/MarshNg/yomilens-dictionaries/blob/main/LICENSES/medical-vi.md).
- **ICD-10-CM 2023 Chinese–English** uses open data from the National Health Insurance Administration, Taiwan; see [LICENSES/icd10-zhtw-en.md](https://github.com/MarshNg/yomilens-dictionaries/blob/main/LICENSES/icd10-zhtw-en.md).
- **Taiwan Medicines** uses open data from the Taiwan Food and Drug Administration; see [LICENSES/tfda-medicines.md](https://github.com/MarshNg/yomilens-dictionaries/blob/main/LICENSES/tfda-medicines.md).
- **Signs and Symptoms (HPO)**: this product is using the Human Phenotype Ontology (version 2026-12-09), http://www.human-phenotype-ontology.org ; see [LICENSES/hpo-symptoms.md](https://github.com/MarshNg/yomilens-dictionaries/blob/main/LICENSES/hpo-symptoms.md).
- **MedlinePlus Health Topics** are courtesy of MedlinePlus from the National Library of Medicine; see [LICENSES/medlineplus-en.md](https://github.com/MarshNg/yomilens-dictionaries/blob/main/LICENSES/medlineplus-en.md).
- **教育部 dictionaries** are by the Ministry of Education, Taiwan (CC BY-ND 3.0 TW), with the wording unchanged; see [LICENSES/moe-taiwan.md](https://github.com/MarshNg/yomilens-dictionaries/blob/main/LICENSES/moe-taiwan.md).

### Korean and Other Languages

- **한국어기초사전 (Korean–Vietnamese, Korean–English, Korean–French, Korean–Chinese)** is by the National Institute of Korean Language, licensed under CC BY-SA 2.0 KR; see [LICENSES/krdict.md](https://github.com/MarshNg/yomilens-dictionaries/blob/main/LICENSES/krdict.md).
- **Wiktionary dictionaries** are by Wiktionary contributors, licensed under CC BY-SA 4.0, via Kaikki and wiktionary-to-yomitan; see [LICENSES/wiktionary.md](https://github.com/MarshNg/yomilens-dictionaries/blob/main/LICENSES/wiktionary.md).

### Tarot

- **Tarot (Vietnamese, English)** uses public-domain pictures and books (Rider-Waite-Smith 1909, Marseille, Sola Busca; A. E. Waite, Book T, Papus) and the MIT-licensed Tarotoo dataset; see [LICENSES/tarot.md](https://github.com/MarshNg/yomilens-dictionaries/blob/main/LICENSES/tarot.md).

### Yomitan

YomiLens uses dictionary formats, language logic, and ideas inspired by the Yomitan ecosystem.

Special thanks to the [Yomitan project](https://github.com/yomidevs/yomitan) and the [Yomitan contributors](https://github.com/yomidevs/yomitan?tab=readme-ov-file#contributing) for building and maintaining the modern popup dictionary tooling that made this workflow possible.

### AI Assistants

YomiLens is made by [MarshNg](https://github.com/MarshNg) with help from [ChatGPT (Codex)](https://github.com/codex) and [Claude](https://github.com/claude).

## <a id="related-links"></a><img src="assets/cat/searching.png" height="56" alt="" align="center"> Related Links

- [Yomitan](https://github.com/yomidevs/yomitan)
- [Yomitan Import](https://github.com/yomidevs/yomitan-import)
- [Yomidevs JMdict Yomitan builds](https://github.com/yomidevs/jmdict-yomitan)
- [EDRDG](https://www.edrdg.org)
- [Jitendex](https://jitendex.org)
- [CC-CEDICT](https://cc-cedict.org)

## <a id="support"></a><img src="assets/cat/found.png" height="56" alt="" align="center"> Support

If these dictionaries or YomiLens help your study workflow, you can support the project here:

[ko-fi.com/marshnguyen](https://ko-fi.com/marshnguyen)

## License

The add-on's code is under the [MIT License](LICENSE). Each dictionary keeps its own license, listed above.
