# -*- coding: utf-8 -*-
"""Make the dictionary previews of the website from the download list.

Reads the list that YomiLens Settings shows, takes a few entries out of each dictionary and
writes them the way the popup shows them:

  previews/index.json       what the Dictionaries page lists
  previews/<id>.json        the sample entries of one dictionary
  public/dict-previews/<id> the pictures in those entries

A dictionary that did not change since the last run is not downloaded again, because every
download adds one to its public count. Use --all after changing this script.

  python3 scripts/build_previews.py [--all] [--zips FOLDER] [id ...]
"""
import argparse
import html
import json
import pathlib
import random
import re
import shutil
import sqlite3
import sys
import tempfile
import urllib.parse
import urllib.request
import zipfile

import pinyin
import popup_render as popup
import sample_words
import term_metadata

MANIFEST_URL = "https://raw.githubusercontent.com/MarshNg/yomilens-dictionaries/main/manifest.json"
SITE = pathlib.Path(__file__).resolve().parent.parent
DATA = SITE / "previews"
PICTURES = SITE / "public" / "dict-previews"
WORDS_SHOWN = 8


def _words(text):
    return [word.strip() for word in text.split(",")]


# Words to show, by dictionary or else by language. Those that a dictionary does not have are
# skipped, and sample_words.py fills up the rest.
WORDS = {
    "zh": _words("緣分,熱鬧,麻煩,朋友,回憶,溫柔,努力,故事"),
    "ja": _words("懐かしい,約束,食べる,桜,頑張る,優しい,図書館,夢"),
    "ko": _words("사랑,친구,바람,꿈,기억,아름답다,재미있다,약속"),
    "en": _words("whisper,dream,curious,wander,promise,gentle,wisdom,thunder"),
    "vi": _words("duyên,nhớ,quê hương,dịu dàng,cà phê,mưa,bạn bè,dũng cảm"),
    "cc-canto-yue-en": _words("鍾意,唔該,靚,食飯,幸福,努力,學習,朋友"),
    "hanviet-final": _words("愛,心,道,夢,花,月,人,學"),
    "jmnedict": _words("宮崎駿,富士山,東京,田中,花子,夏目漱石,京都,桜"),
    "kanjidic-en": _words("愛,夢,桜,雨,道,食,心,海"),
    "kanjidic-fr": _words("愛,夢,桜,雨,道,食,心,海"),
    "kanjidic-vi": _words("愛,夢,桜,雨,道,食,心,海"),
    "kanjium-pitch-accents": _words("橋,箸,端,雨,飴,食べる,約束,友達"),
    "wiktionary-ja-zh-cn": _words("桜,可愛い,山,風,魂,光,河童,将棋"),
    "wiktionary-ja-zh-tw": _words("桜,可愛い,山,風,魂,光,河童,将棋"),
    "moe-idioms": _words("畫蛇添足,守株待兔,井底之蛙,塞翁失馬,對牛彈琴,狐假虎威,自相矛盾,一鳴驚人"),
    "opendict-north-korean": _words("곽밥,손기척,살결물,달린옷,직승기,로동,녀성,래일"),
    "opendict-old-korean": _words("ᄆᆞᅀᆞᆷ,하ᄂᆞᆯ,사ᄅᆞᆷ,나모,ᄀᆞᄅᆞᆷ,ᄇᆞᄅᆞᆷ,곶,어리다"),
    "medical-en-illustrated": _words("heart,migraine,pneumonia,cerebellum,malaria,femur,asthma,stomach"),
    "anatomy-3d": _words("heart,skull,hippocampus,femur,liver,scapula,cerebellum,aorta"),
    "pathology-students-en": _words("infarct,granuloma,thrombosis,metastasis,edema,atherosclerosis,cirrhosis,apoptosis"),
    "physiology-students-en": _words("action potential,homeostasis,cardiac output,insulin,reflex,hemoglobin,nephron,synapse"),
    "histology-students-en": _words("epithelium,osteocyte,goblet cell,myelin,cartilage,lymph node,villi,neutrophil"),
    "anatomy-students-en": _words("heart,brachial plexus,femoral triangle,rotator cuff,inguinal canal,carpal tunnel,spleen,vagus nerve"),
    "neuroanatomy-students-en": _words("thalamus,cerebellum,aphasia,circle of willis,septum pellucidum,horner syndrome,stroke,corpus callosum"),
    "embryology-students-en": _words("karyotype,placenta,neural crest,spina bifida,notochord,cleft lip,fertilization,blastocyst"),
    "microbiology-students-en": _words("anthrax,gram stain,malaria,escherichia coli,measles,tuberculosis,penicillin,candida"),
    "clinical-signs-students-en": _words("jaundice,cyanosis,clubbing,vertigo,murphy sign,petechiae,heart murmur,papilledema"),
    "gray-1918-en": _words("heart,skull,scapula,femur,clavicle,patella,trachea,hippocampus"),
    "skin-1909-en": _words("ringworm,shingles,freckles,acne,scabies,impetigo,chloasma,psoriasis"),
    "cdc-infection-pictures-en": _words("malaria,influenza,Hard Tick,tuberculosis,cholera,rabies,anthrax,measles"),
    "hpo-symptoms": _words("fever,vertigo,insomnia,cough,tachycardia,jaundice,eczema,seizure"),
    "medlineplus-en": _words("migraine,asthma,insomnia,anemia,vertigo,measles,headache,hypertension"),
    "ncit-en": _words("asthma,heart,malaria,liver,measles,vertigo,seizure,femur"),
    "medical-vi": _words("tim,đau đầu,loãng xương,hen phế quản,mất ngủ,viêm phổi,đái tháo đường,migraine"),
    "medical-en-zhtw": _words("肺炎,asthma,高血壓,diaphragm,氣喘,tachycardia,psoriasis,貧血"),
    "icd10-zhtw-en": _words("肺炎,appendicitis,偏頭痛,cough,痛風,malaria,高血壓,J18.9"),
    "tfda-medicines": _words("普拿疼,aspirin,ibuprofen,metformin,立普妥,amoxicillin,nebivolol,保麗膚"),
    "medicinal-plants-en": _words("foxglove,saffron,opium poppy,chamomile,cacao,ginger,licorice,common tobacco"),
    "medicinal-plants-vi": _words("nghệ,gừng,quế,lô hội,thuốc phiện,cacao,saffron,foxglove"),
    "culpeper-herbal-en": _words("rosemary,lavender,sage,nettle,wormwood,garlic,dandelion,foxglove"),
    "kings-dispensatory-en": _words("ginger,cinnamon,peppermint,digitalis,saffron,licorice,aloe,ginseng"),
    "old-astrology-en": _words("ascendant,retrograde,combust,trine,horoscope,conjunction,zodiac,Saturn"),
    "star-lore-en": _words("Sirius,Orion,Pleiades,Algol,Vega,Polaris,Aldebaran,Andromeda"),
    "kaiyuan-zhanjing-zh": _words("彗星,日蝕,月蝕,熒惑,歲星,北斗,織女,流星"),
    "bible-people-en-vi": _words("Moses,David,Ruth,Solomon,Goliath,Peter,Mary Magdalene,Phi-e-rơ"),
    "greek-roman-mythology-en": _words("Zeus,Athena,Medusa,Hercules,Persephone,Orpheus,Achilles,Minotaur"),
    "norse-mythology-en": _words("Odin,Thor,Loki,Freyja,Ragnarok,Fenrir,Valkyries,Valhalla"),
    "egyptian-mythology-en": _words("Osiris,Isis,Anubis,Ra,Thoth,Horus,Bastet,Hathor"),
    "chinese-mythology-zh-en": _words("嫦娥,盤古,女媧,白澤,精衛,相柳,西王母,龍馬"),
    "wiktionary-hi-en": _words("पानी,दोस्त,किताब,ख़ुशी,सपना,तितली,चाँद,सीखना"),
    "dcs-sa-en": _words("योग,धर्म,अहिंसा,आत्मन्,गुरु,शान्ति,गच्छति,योगश्चित्तवृत्तिनिरोधः"),
    "mitra-sa-zh": _words("निर्वाण,करुणा,बोधिसत्त्व,कुलपुत्र,प्रज्ञा,शून्यता,तथागत,गच्छति"),
    "mitra-sa-vi": _words("निर्वाण,करुणा,बोधिसत्त्व,कुलपुत्र,प्रज्ञा,शून्यता,तथागत,गच्छति"),
    "wiktionary-hi-vi": _words("पानी,दोस्त,किताब,ख़ुशी,सपना,चाँद,सीखना,लड़कों"),
    "hindu-mythology-en": _words("Shiva,Vishnu,Ganesha,Rama,Draupadi,Surya,Kalki,Hanuman"),
    "hong-lau-mong-zh-vi-en": _words("林黛玉,賈寶玉,薛寶釵,王熙鳳,通靈寶玉,金陵十二釵,葬花吟,劉姥姥"),
    "truyen-kieu-vi-en": _words("Thúy Kiều,Kim Trọng,Từ Hải,Hoạn Thư,Sở Khanh,Tú Bà,bể dâu,Đạm Tiên"),
    "tam-quoc-zh-vi-en": _words("關羽,曹操,諸葛亮,貂蟬,桃園結義,空城計,三顧茅廬,赤兔馬"),
    "tay-du-ky-zh-vi-en": _words("孫悟空,豬八戒,唐僧,牛魔王,鐵扇公主,人參果,五行山,芭蕉扇"),
    "thuy-hu-zh-vi-en": _words("宋江,武松,魯智深,林沖,李逵,潘金蓮,智取生辰綱,替天行道"),
    "lieu-trai-zh-vi-en": _words("聶小倩,畫皮,嬰寧,勞山道士,促織,陸判,阿寶,燕赤霞"),
    "than-khuc-en-vi": _words("Beatrice,Virgil,Francesca da Rimini,Charon,Ugolino,limbo,Minos,Celestial Rose"),
    "shakespeare-en-vi": _words("Hamlet,Falstaff,Lady Macbeth,Caliban,green-eyed monster,wherefore,sea change,all the world's a stage"),
    "encyclopaedia-of-occultism-en": _words("witchcraft,kabala,John Dee,Abraxas,Paracelsus,Cagliostro,pentagram,grimoire"),
    "ten-thousand-dreams-en": _words("snakes,teeth,water,flying,cat,fire,wedding,ghost"),
    "palmistry-cheiro-en": _words("line of life,line of head,line of heart,line of destiny,thumb,mount of Venus,square hand,girdle of Venus"),
    "i-ching-zh-en": _words("乾,既濟,泰,亢龍有悔,八卦,明夷,謙,坎卦"),
    "shenxiang-quanbian-zh-en": _words("桃花眼,龍眉,十二宮,眉相,金龜紋,懸膽鼻,面痣,櫻桃口"),
    "zhougong-dreams-zh": _words("蛇,牙齒,魚,龍,下雨,棺,飛,夢見水"),
    "astronomy-en": _words("black hole,solar eclipse,Milky Way Galaxy,phases of the Moon,meteor shower,Oort cloud,white dwarf,parallax"),
    "physical-geology-en": _words("tsunami,subduction zone,karst,syncline,barrier reef,rock cycle,lahar,gabbro"),
    "botanical-morphology-en": _words("raceme,pedicel,kidney shaped,cotyledons,rhizoma,bulb,hastate,calyptra"),
    "buddhist-terms-zh-en": _words("緣起,般若,涅槃,菩薩,慈悲,無常,禪,觀音"),
    "chinese-offices-zh-en": _words("禮部,宰相,太監,知縣,御史,翰林院,大司成,司天監"),
    "tarot-vietnamese": _words("gã khờ,ngôi sao,mặt trăng,nữ tư tế,bánh xe số phận,tòa tháp,ba kiếm,ác quỷ"),
    "tarot-english": _words("the fool,the star,the moon,the high priestess,wheel of fortune,the tower,three of swords,the hermit"),
}


class Dictionary:
    """An opened dictionary ZIP: its rows for a word, its styles and its pictures."""

    def __init__(self, path):
        self.zip = zipfile.ZipFile(path)
        self.index = json.loads(self.zip.read("index.json"))
        self.css = popup_css(self.zip)
        self.kanji = {}
        self.db = sqlite3.connect(":memory:")
        self.db.executescript(
            "CREATE TABLE term (term, gloss, source_id);"
            "CREATE TABLE kanji (character, source_id);"
            "CREATE TABLE source (id INTEGER PRIMARY KEY, title, display_title, enabled, priority);"
            "INSERT INTO source VALUES (1, '', '', 1, 1);")
        term_metadata.ensure_schema(self.db)
        for name in sorted(self.zip.namelist(), key=lambda n: [int(p) if p.isdigit() else p for p in re.split(r"(\d+)", n)]):
            if name.startswith("term_bank_"):
                self.db.executemany("INSERT INTO term VALUES (?, ?, 1)", (
                    (row[0], json.dumps(row, ensure_ascii=False)) for row in self._json(name)))
            elif name.startswith("term_meta_bank_"):
                term_metadata.import_bank(self.db, self._text(name), 1)
            elif name.startswith("kanji_bank_"):
                popup._parse_kanji_bank_payload(self._text(name), self._add_kanji)
        self.db.execute("CREATE INDEX by_term ON term (term)")
        self.db.executemany("INSERT INTO kanji VALUES (?, 1)", ((char,) for char in self.kanji))

    def _text(self, name):
        return self.zip.read(name).decode("utf-8-sig")

    def _json(self, name):
        return json.loads(self._text(name))

    def _add_kanji(self, char, *rest):
        self.kanji.setdefault(char, rest)

    def entries(self, word):
        """[(reading, labels, glosses)] as the add-on stores them."""
        found = []
        rows = [json.loads(row[0]) for row in self.db.execute("SELECT gloss FROM term WHERE term=? ORDER BY rowid", (word,))]
        popup._parse_term_bank_payload(json.dumps(rows, ensure_ascii=False), lambda _term, reading, glosses: found.append((reading, glosses)))
        return found

    def words(self, wanted, count):
        """`count` words to show: the wanted ones it has, then others it suggests itself."""
        known = [word for word in wanted if self.kanji.get(word) or self._has(word)]
        if len(known) < count and not self.kanji and self.db.execute("SELECT 1 FROM term LIMIT 1").fetchone():
            known += sample_words.for_dictionary(self.db, 1, 40, random.Random(7))
        return list(dict.fromkeys(known))[:count]

    def _has(self, word):
        return any(self.db.execute(f"SELECT 1 FROM {table} WHERE term=? LIMIT 1", (word,)).fetchone()
                   for table in ("term", "term_metadata"))


def popup_css(archive):
    if "styles.css" not in archive.namelist():
        return ""
    css = archive.read("styles.css").decode("utf-8-sig", errors="replace")
    return css.replace(".yomitan-glossary ", "")


def term_html(word, content):
    size = "t en-term" if re.search(r"[A-Za-z]", word) else "t"
    return (f"<div class='term'><div class='term-title-row'><div class='{size}'>{popup._esc(word)}</div></div>"
            f"{content}</div>")


def section_html(title, reading, word, body):
    """One dictionary section of the popup. See _Handler._render in the add-on."""
    return ("<div class='dictionary-reading-section'><div class='dictionary-heading'>"
            f"<div class='src'>{popup._esc(title)}</div></div>"
            "<div class='reading-group'><div class='reading-column'>"
            f"<span class='r'>{pinyin.render(reading, word)}</span></div>"
            f"<div class='reading-definitions'>{body}</div></div></div>")


def word_html(dictionary, title, word):
    if word in dictionary.kanji:
        return kanji_html(title, word, *dictionary.kanji[word])
    entries = dictionary.entries(word)[:8]
    if not entries:
        readings = [row[0] for row in dictionary.db.execute(
            "SELECT DISTINCT reading FROM term_metadata WHERE term=? AND kind='pitch'", (word,))]
        return term_html(word, "".join(
            section_html(title, reading, word, term_metadata.render_metadata(dictionary.db, word, [reading], "pitch"))
            for reading in readings))
    groups = {}
    for number, (reading, glosses) in enumerate(entries, start=1):
        labels = [x for gloss in glosses if gloss.startswith("@@entrymeta\t") for x in gloss.split("\t")[1:]]
        labels = [label for i, label in enumerate(labels)
                  if not set(label.split()) <= {word for other in labels[:i] for word in other.split()}]
        head = "".join(f"<span class='entry-tag'>{popup._esc(label)}</span>" for label in labels)
        if len(entries) > 1:
            head = f"<span class='entry-num'>{number}.</span>" + head
        lines, structured = [], False
        for gloss in glosses:
            for line in [gloss] if gloss.startswith("@@html\t") else gloss.split("\n"):
                structured = structured or line.startswith("@@")
                lines.append(popup._render_gloss_line(line))
        body = "".join(lines) if structured else "<br>".join(filter(None, lines))
        head = f"<div class='entry-head'>{head}</div>" if head else ""
        groups.setdefault(reading, []).append(f"<div class='def'><div class='g'>{head}{body}</div></div>")
    return term_html(word, "".join(
        section_html(title, reading, word, "".join(parts)) for reading, parts in groups.items()))


def kanji_html(title, char, onyomi, kunyomi, tags, meanings, stats):
    """The card of the Kanji tab, without its buttons. See renderKanjiCard in the add-on."""
    esc = popup._esc
    rows = "".join(f"<div class='kanji-row'><span class='kanji-label'>{name}:</span> {esc(value)}</div>"
                   for name, value in (("On", onyomi), ("Kun", kunyomi), ("Tags", tags)) if value)
    pills = "".join(f"<span class='kanji-pill'>{name}: {esc(str(stats[name]))}</span>"
                    for name in ("strokes", "grade", "jlpt", "freq", "skip") if stats.get(name))
    return (f"<div class='kanji-card'><div class='kanji-head'><div class='kanji-char'>{esc(char)}</div>"
            f"<div class='kanji-main'><div class='kanji-meaning'>{esc('; '.join(meanings))}</div>{rows}"
            f"<div class='kanji-meta'>{pills}</div><div class='kanji-src'>{esc(title)}</div></div></div></div>")


def make_preview(entry, path):
    """Write the sample entries and pictures of one dictionary."""
    dictionary = Dictionary(path)
    name = entry["id"]
    words, _explained, _kind = popup._dict_pair(entry)
    wanted = WORDS.get(name) or WORDS.get(words[0], [])
    folder = PICTURES / name
    shutil.rmtree(folder, ignore_errors=True)
    pictures = {}

    def picture(match):
        inside = urllib.parse.unquote(match.group(1))
        if inside not in pictures:
            folder.mkdir(parents=True, exist_ok=True)
            pictures[inside] = f"{len(pictures) + 1}{pathlib.PurePosixPath(inside).suffix.lower()}"
            (folder / pictures[inside]).write_bytes(dictionary.zip.read(inside))
        return f"__PICTURES__/{pictures[inside]}"

    entries = []
    for word in dictionary.words(wanted, WORDS_SHOWN):
        markup = re.sub(r"__YOMI_RESOURCE__(.*?)__(?=\")", picture, word_html(dictionary, entry["title"], word))
        entries.append({"word": word, "html": markup})
    if not entries:
        raise ValueError("no entries to show")
    write(DATA / f"{name}.json", {
        "entries": entries,
        "css": dictionary.css,
        "credit": str(dictionary.index.get("attribution") or "").strip(),
    })
    first = re.search(r"__PICTURES__/([^\"]+)", " ".join(item["html"] for item in entries))
    return {"words": [item["word"] for item in entries], "picture": first and first.group(1)}


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("ids", nargs="*", help="only these dictionaries")
    parser.add_argument("--all", action="store_true", help="also the ones that did not change")
    parser.add_argument("--zips", type=pathlib.Path, help="folder with <id>.zip, used instead of downloading")
    args = parser.parse_args()

    with urllib.request.urlopen(MANIFEST_URL, timeout=30) as response:
        manifest = json.load(response)
    index_path = DATA / "index.json"
    before = {item["id"]: item for item in json.loads(index_path.read_text("utf-8"))} if index_path.exists() else {}
    index, failed = [], []
    for entry in manifest:
        name = entry["id"]
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", name):
            failed.append(name)
            continue
        old = before.get(name)
        made = old and {key: old[key] for key in ("words", "picture", "updated")}
        changed = not old or old["updated"] != entry.get("updated", "")
        if changed or args.all or name in args.ids:
            if not args.ids or name in args.ids:
                print(name, flush=True)
                try:
                    if args.zips and (args.zips / f"{name}.zip").exists():
                        made = make_preview(entry, args.zips / f"{name}.zip")
                    else:
                        with tempfile.NamedTemporaryFile(suffix=".zip") as file:
                            with urllib.request.urlopen(entry["url"], timeout=120) as response:
                                shutil.copyfileobj(response, file)
                            file.flush()
                            made = make_preview(entry, file.name)
                    made["updated"] = entry.get("updated", "")
                except Exception as error:  # keep the others, and the old preview of this one
                    print(f"  failed: {error!r}", file=sys.stderr)
                    failed.append(name)
        if made:
            words, explained, kind = popup._dict_pair(entry)
            index.append({
                "id": name, "title": entry["title"], "description": entry.get("description", ""),
                "size": entry.get("size_mb"), "url": entry["url"], "group": entry.get("lang", ""),
                "from": words, "to": explained, "kind": kind, **made,
            })
    listed = {item["id"] for item in index}
    for name in before.keys() - listed:  # taken off the download list
        (DATA / f"{name}.json").unlink(missing_ok=True)
        shutil.rmtree(PICTURES / name, ignore_errors=True)
    write(index_path, index)
    print(f"{len(index)} dictionaries" + (f", failed: {', '.join(failed)}" if failed else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
