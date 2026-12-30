# -*- coding: utf-8 -*-
"""How the YomiLens popup turns a dictionary entry into HTML.

Copied without changes from the add-on's __init__.py, so that the previews on the website
look like the popup. Copy again when these functions change there.
"""
import json
import re
import urllib.parse

def _esc(s):
    return (s or "").replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

def _attr(s):
    return _esc(str(s or "")).replace('"', "&quot;")

def _html_txt(s):
    return _esc(s).replace("\n", "<br>")

def _normalize_internal_lookup_href(href):
    href = str(href or "")
    if href.startswith("?query="):
        return "?q=" + href[len("?query="):]
    return href

def _normalize_internal_lookup_links(markup):
    """Normalize Yomitan's internal links without reserializing dictionary HTML."""
    return re.sub(
        r'''(\bhref\s*=\s*["'])\?query=''',
        r"\1?q=",
        str(markup or ""),
        flags=re.IGNORECASE,
    )

def _preserve_html_text_newlines(markup):
    """Render semantic newlines in HTML text without modifying tags or attributes."""
    parts = re.split(r"(<[^>]+>)", str(markup or ""))
    for index in range(0, len(parts), 2):
        if parts[index].strip():
            parts[index] = re.sub(r"\r\n?|\n", "<br>", parts[index])
    return "".join(parts)

def _render_gloss_line(line):
    line = (line or "").strip()
    if not line:
        return ""
    if line.startswith("@@"):
        parts = line.split("\t")
        kind = parts[0]
        if kind == "@@html" and len(parts) >= 2:
            payload = _normalize_internal_lookup_links(line.split("\t", 1)[1])
            payload = _preserve_html_text_newlines(payload)
            return f"<div class='structured-gloss'>{payload}</div>"
        if kind == "@@entrymeta":
            return ""
        if kind == "@@tags":
            tags = "".join(f"<span class='pos-tag'>{_esc(x)}</span>" for x in parts[1:] if x)
            return f"<div class='gloss-tags'>{tags}</div>"
        if kind == "@@sense" and len(parts) >= 3:
            return f"<div class='sense-line'><span class='sense-num'>{_esc(parts[1])}</span><span>{_html_txt(parts[2])}</span></div>"
        if kind == "@@sense-cont" and len(parts) >= 2:
            return f"<div class='sense-cont'>{_html_txt(parts[1])}</div>"
        if kind == "@@note" and len(parts) >= 2:
            return f"<div class='gloss-note'><span class='gloss-label'>Note</span>{_html_txt(parts[1])}</div>"
        if kind == "@@xref" and len(parts) >= 2:
            return f"<div class='gloss-xref'><span class='gloss-label'>See also</span>{_html_txt(parts[1])}</div>"
        if kind == "@@example-ja" and len(parts) >= 2:
            return f"<div class='gloss-example ja-example'>{_html_txt(parts[1])}</div>"
        if kind == "@@example-en" and len(parts) >= 2:
            return f"<div class='gloss-example en-example'>{_html_txt(parts[1])}</div>"
    return _html_txt(line)

def _structured_text(node):
    if node is None:
        return ""
    if isinstance(node, str):
        return node
    if isinstance(node, (int, float)):
        return str(node)
    if isinstance(node, list):
        return "".join(_structured_text(x) for x in node)
    if isinstance(node, dict):
        if node.get("tag") == "rt":
            return ""
        data = node.get("data")
        if isinstance(data, dict) and data.get("content") == "attribution":
            return ""
        if isinstance(data, dict) and data.get("content") == "attribution-footnote":
            return ""
        return _structured_text(node.get("content"))
    return str(node)

def _structured_kind(node):
    if isinstance(node, dict):
        data = node.get("data")
        if isinstance(data, dict):
            return data.get("content")
    return None

def _structured_children(node):
    if isinstance(node, dict):
        content = node.get("content")
        return content if isinstance(content, list) else [content]
    if isinstance(node, list):
        return node
    return []

def _find_structured(node, kind):
    out = []
    if isinstance(node, list):
        for x in node:
            out.extend(_find_structured(x, kind))
        return out
    if not isinstance(node, dict):
        return out
    if _structured_kind(node) == kind:
        out.append(node)
    for child in _structured_children(node):
        out.extend(_find_structured(child, kind))
    return out

_STRUCTURED_TAGS = {
    "a", "br", "div", "span", "table", "thead", "tbody", "tfoot", "tr", "td", "th",
    "ul", "ol", "li", "details", "summary", "ruby", "rt", "rp", "b", "i", "strong", "em", "img",
}

def _structured_class(data):
    if not isinstance(data, dict):
        return ""
    parts = []
    for key in ("lisaan", "content"):
        val = data.get(key)
        if val:
            slug = re.sub(r"[^a-zA-Z0-9_-]+", "-", str(val)).strip("-").lower()
            if slug:
                parts.append(f"yomi-{slug}")
    return " ".join(parts)

_STRUCTURED_STYLE_PROPERTIES = {
    "fontStyle": "font-style", "fontWeight": "font-weight", "fontSize": "font-size",
    "color": "color", "background": "background", "backgroundColor": "background-color",
    "textDecorationLine": "text-decoration-line", "textDecorationStyle": "text-decoration-style",
    "textDecorationColor": "text-decoration-color", "borderColor": "border-color",
    "borderStyle": "border-style", "borderRadius": "border-radius", "borderWidth": "border-width",
    "clipPath": "clip-path", "verticalAlign": "vertical-align", "textAlign": "text-align",
    "textEmphasis": "text-emphasis", "textShadow": "text-shadow", "margin": "margin",
    "marginTop": "margin-top", "marginLeft": "margin-left", "marginRight": "margin-right",
    "marginBottom": "margin-bottom", "padding": "padding", "paddingTop": "padding-top",
    "paddingLeft": "padding-left", "paddingRight": "padding-right", "paddingBottom": "padding-bottom",
    "wordBreak": "word-break", "whiteSpace": "white-space", "cursor": "cursor",
    "listStyleType": "list-style-type",
}

def _structured_styles(style):
    if not isinstance(style, dict):
        return []
    out = []
    for source_key, css_key in _STRUCTURED_STYLE_PROPERTIES.items():
        value = style.get(source_key)
        if isinstance(value, list):
            value = " ".join(str(x) for x in value)
        if not isinstance(value, (str, int, float)):
            continue
        value = str(value).replace("\x00", "").strip()
        if value and len(value) <= 1000:
            out.append(f"{css_key}:{value}")
    return out

def _structured_data_attrs(data):
    if not isinstance(data, dict):
        return []
    attrs = []
    for key, value in data.items():
        name = re.sub(r"[^a-zA-Z0-9_-]+", "-", str(key)).strip("-").lower()
        if not name or not isinstance(value, (str, int, float)):
            continue
        attrs.append(f'data-sc-{name}="{_attr(str(value))}"')
    return attrs

def _render_structured_html(node):
    if node is None:
        return ""
    if isinstance(node, str):
        return _esc(node)
    if isinstance(node, (int, float)):
        return _esc(str(node))
    if isinstance(node, list):
        return "".join(_render_structured_html(x) for x in node)
    if not isinstance(node, dict):
        return _esc(str(node))

    tag = str(node.get("tag") or "span").lower()
    if tag not in _STRUCTURED_TAGS:
        tag = "span"
    data = node.get("data")
    cls = _structured_class(data)
    attrs = _structured_data_attrs(data)
    styles = _structured_styles(node.get("style"))
    if cls:
        attrs.append(f'class="{_attr(cls)}"')
    lang = node.get("lang")
    if lang:
        attrs.append(f'lang="{_attr(lang)}"')
        if str(lang).lower().startswith("ar"):
            attrs.append('dir="rtl"')
    if tag == "a":
        href = _normalize_internal_lookup_href(node.get("href"))
        if href.startswith(("http://", "https://")):
            attrs.append(f'href="{_attr(href)}"')
            attrs.append('target="_blank"')
            attrs.append('rel="noreferrer"')
        elif href.startswith("?q="):
            attrs.append(f'href="{_attr(href)}"')
    if tag in ("td", "th"):
        for source_key, html_key in (("rowSpan", "rowspan"), ("colSpan", "colspan")):
            val = node.get(source_key)
            if isinstance(val, int) and val > 1:
                attrs.append(f'{html_key}="{val}"')
    if tag == "img":
        path = str(node.get("path") or "").strip()
        if path:
            attrs.append(f'src="__YOMI_RESOURCE__{urllib.parse.quote(path, safe="")}__"')
        # QtWebEngine can postpone a lazy image until after the popup has settled,
        # leaving the first render with a broken placeholder. Dictionary assets are
        # local and small, so eager loading is more reliable here.
        attrs.append('loading="eager"')
        attrs.append('decoding="async"')
        attrs.append('class="yomi-img"')
        width = node.get("width")
        height = node.get("height")
        units = str(node.get("sizeUnits") or "").lower()
        if isinstance(width, (int, float)) and width > 0:
            styles.append(f"width:{width}{'em' if units == 'em' else 'px'}")
        if isinstance(height, (int, float)) and height > 0:
            styles.append(f"height:{height}{'em' if units == 'em' else 'px'}")
    if styles:
        attrs.append(f'style="{_attr(";".join(styles))}"')
    if tag == "details" and node.get("open") is True:
        attrs.append("open")
    attr_text = (" " + " ".join(attrs)) if attrs else ""
    if tag == "br":
        return "<br>"
    if tag == "img":
        return f"<img{attr_text}>"
    inner = _render_structured_html(node.get("content"))
    return f"<{tag}{attr_text}>{inner}</{tag}>"

_CIRCLED_NUMS = "①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳"

def _sense_number(node, idx):
    style = node.get("style") if isinstance(node, dict) else None
    marker = ""
    if isinstance(style, dict):
        marker = str(style.get("listStyleType") or "").strip().strip('"').strip("'")
    if not marker:
        marker = _CIRCLED_NUMS[idx - 1] if 1 <= idx <= len(_CIRCLED_NUMS) else f"{idx}."
    return marker

def _collect_structured_glossary(node):
    out = []
    for gnode in _find_structured(node, "glossary"):
        content = gnode.get("content") if isinstance(gnode, dict) else None
        items = content if isinstance(content, list) else [content]
        for item in items:
            text = _structured_text(item).strip()
            if text:
                out.append(text)
    return out

def _collect_structured_note(node):
    out = []
    for kind in ("sense-note-content", "notes"):
        for n in _find_structured(node, kind):
            text = _structured_text(n).strip()
            if text:
                out.append(text)
    return out

def _collect_structured_xrefs(node):
    out = []
    for xref in _find_structured(node, "xref"):
        label = " ".join(_structured_text(x).strip() for x in _find_structured(xref, "xref-content") if _structured_text(x).strip())
        gloss = " ".join(_structured_text(x).strip() for x in _find_structured(xref, "xref-glossary") if _structured_text(x).strip())
        label = re.sub(r"^See also\s*", "", label).strip()
        text = " ".join(x for x in (label, gloss) if x)
        if text:
            out.append(text)
    return out

def _collect_structured_examples(node):
    out = []
    for ex in _find_structured(node, "example-sentence"):
        ja = " ".join(_structured_text(x).strip() for x in _find_structured(ex, "example-sentence-a") if _structured_text(x).strip())
        en = " ".join(_structured_text(x).strip() for x in _find_structured(ex, "example-sentence-b") if _structured_text(x).strip())
        if ja:
            out.append(("ja", ja))
        if en:
            out.append(("en", en))
    return out

def _collect_structured_sense_groups(node):
    blocks = []
    for group in _find_structured(node, "sense-group"):
        lines = []
        tags = []
        for t in _find_structured(group, "part-of-speech-info"):
            text = _structured_text(t).strip()
            if text and text not in tags:
                tags.append(text)
        if tags:
            lines.append("@@tags\t" + "\t".join(tags))

        senses = _find_structured(group, "sense")
        for idx, sense in enumerate(senses, start=1):
            glosses = _collect_structured_glossary(sense)
            if glosses:
                marker = _sense_number(sense, idx)
                lines.append(f"@@sense\t{marker}\t{glosses[0]}")
                for g in glosses[1:]:
                    lines.append(f"@@sense-cont\t{g}")
            for note in _collect_structured_note(sense):
                lines.append(f"@@note\t{note}")
            for xref in _collect_structured_xrefs(sense):
                lines.append(f"@@xref\t{xref}")
            for lang, text in _collect_structured_examples(sense):
                lines.append(f"@@example-{lang}\t{text}")

        if lines:
            blocks.append("\n".join(lines))
    return blocks

def _collect_structured_glosses(node):
    grouped = _collect_structured_sense_groups(node)
    if grouped:
        return grouped
    out = []
    if isinstance(node, list):
        for x in node:
            out.extend(_collect_structured_glosses(x))
        return out
    if not isinstance(node, dict):
        return out

    data = node.get("data")
    if isinstance(data, dict) and data.get("content") == "glossary":
        content = node.get("content")
        items = content if isinstance(content, list) else [content]
        for item in items:
            text = _structured_text(item).strip()
            if text:
                out.append(text)
        return out

    out.extend(_collect_structured_glosses(node.get("content")))
    return out

def _clean_glosses(g):
    # Yomitan dictionaries may store glossary as plain text, {"glossary": ...},
    # or structured-content (Jitendex/JMdict).
    if isinstance(g, str):
        return [g.strip()] if g.strip() else []
    if isinstance(g, dict):
        if "glossary" in g:
            text = str(g.get("glossary") or "").strip()
            return [text] if text else []
        if g.get("type") == "structured-content":
            content = g.get("content")
            html = _render_structured_html(content).strip()
            if html:
                return [f"@@html\t{html}"]
            text = _structured_text(content).strip()
            return [text] if text else []
        glosses = _collect_structured_glosses(g)
        if glosses:
            return glosses
        text = _structured_text(g).strip()
        return [text] if text else []
    text = str(g).strip()
    return [text] if text else []

def _parse_term_bank_payload(text, sink_add):
    """Đọc 1 file term_bank (array JSON lớn hoặc NDJSON) và đẩy vào sink_add(term, reading, glosses)."""
    data = None
    try:
        data = json.loads(text)
        if isinstance(data, dict) and "entries" in data and isinstance(data["entries"], list):
            data = data["entries"]
    except Exception:
        # NDJSON fallback
        data = []
        for ln in text.splitlines():
            ln = ln.strip()
            if not ln:
                continue
            try:
                data.append(json.loads(ln))
            except Exception:
                pass

    if not isinstance(data, list):
        return

    for ent in data:
        if not isinstance(ent, list) or not ent:
            continue
        term = str(ent[0]) if len(ent) >= 1 else ""
        reading = str(ent[1]) if len(ent) >= 2 and isinstance(ent[1], str) else ""
        if not term:
            continue

        glosses = []
        entry_meta = []
        if len(ent) > 2 and isinstance(ent[2], str) and ent[2].strip():
            entry_meta.append(ent[2].strip())
        # ent[3] holds inflection rules, not a label to show.
        if len(ent) > 7 and isinstance(ent[7], str) and ent[7].strip():
            entry_meta.append(ent[7].strip())

        # Ưu tiên tuyệt đối: cột 6 (index 5) theo format Yomichan
        if len(ent) > 5 and isinstance(ent[5], list):
            cand = ent[5]
            for g in cand:
                glosses.extend(_clean_glosses(g))

        # Fallback: nếu bộ nào “lạ” không để ở index 5, quét các list còn lại
        if not glosses:
            for x in ent[2:]:
                if isinstance(x, list):
                    for g in x:
                        glosses.extend(_clean_glosses(g))
                    if glosses:
                        break

        if glosses:
            if entry_meta:
                glosses = ["@@entrymeta\t" + "\t".join(entry_meta)] + glosses
            sink_add(term, reading, glosses)

_KANJI_READING_PREFIX_RE = re.compile(r"^\s*\[([^\]\r\n]+)\]\s*")

def _clean_kanji_meanings(meanings, readings):
    reading_set = {
        token.casefold()
        for token in re.split(r"[\s,;/・]+", str(readings or "").strip())
        if token
    }
    cleaned = []
    for raw in meanings if isinstance(meanings, list) else []:
        text = str(raw or "").strip()
        match = _KANJI_READING_PREFIX_RE.match(text)
        if match and match.group(1).strip().casefold() in reading_set:
            text = text[match.end():].strip()
        if text:
            cleaned.append(text)
    return cleaned

def _parse_kanji_bank_payload(text, sink_add):
    try:
        data = json.loads(text)
        if isinstance(data, dict) and "entries" in data and isinstance(data["entries"], list):
            data = data["entries"]
    except Exception:
        data = []
        for ln in text.splitlines():
            ln = ln.strip()
            if not ln:
                continue
            try:
                data.append(json.loads(ln))
            except Exception:
                pass
    if not isinstance(data, list):
        return
    for ent in data:
        if not isinstance(ent, list) or not ent:
            continue
        ch = str(ent[0] or "").strip()
        if not ch:
            continue
        onyomi = str(ent[1] or "").strip() if len(ent) > 1 else ""
        kunyomi = str(ent[2] or "").strip() if len(ent) > 2 else ""
        tags = str(ent[3] or "").strip() if len(ent) > 3 else ""
        meanings = ent[4] if len(ent) > 4 and isinstance(ent[4], list) else []
        meanings = _clean_kanji_meanings(meanings, onyomi)
        stats = ent[5] if len(ent) > 5 and isinstance(ent[5], dict) else {}
        sink_add(ch, onyomi, kunyomi, tags, meanings, stats)

_DICT_PAIRS = {
    "hanviet-final": ("zh", "vi", ""),
    "en-en-dict": ("en", "en", ""),
    "en-vi-dict": ("en", "vi", ""),
    "medical-en-illustrated": ("en", "en", "Pictures"),
    "hpo-symptoms": ("en", "en", "Symptoms"),
    "medlineplus-en": ("en", "en", "Health topics"),
    "medical-vi": ("vi en", "vi", "Pictures"),
    "medical-en-zhtw": ("en zh", "zh en", "Term names"),
    "icd10-zhtw-en": ("en zh", "zh en", "Disease names"),
    "tfda-medicines": ("zh en", "zh", "Medicines"),
    "tarot-vietnamese": ("vi en zh", "vi", "Pictures"),
    "tarot-english": ("en", "en", "Pictures"),
    "cedict-en": ("zh", "en", ""),
    "cedict-fr": ("zh", "fr", ""),
    "cedict-vi": ("zh", "vi", ""),
    "moe-concised": ("zh", "zh", ""),
    "moe-revised": ("zh", "zh", ""),
    "moe-idioms": ("zh", "zh", "Idioms"),
    "jitendex": ("ja", "en", ""),
    "jmdict-english": ("ja", "en", ""),
    "jmnedict": ("ja", "en", "Names"),
    "kanjidic-en": ("ja", "en", "Kanji"),
    "kanjidic-fr": ("ja", "fr", "Kanji"),
    "kanjidic-vi": ("ja", "vi", "Kanji"),
    "kanjium-pitch-accents": ("ja", "", "Pitch accent"),
    "krdict-ko-vi": ("ko", "vi", ""),
    "krdict-ko-en": ("ko", "en", ""),
    "wiktionary-fr-en": ("fr", "en", ""),
    "wiktionary-fr-vi": ("fr", "vi", ""),
    "wiktionary-de-en": ("de", "en", ""),
    "wiktionary-es-en": ("es", "en", ""),
    "wiktionary-ru-en": ("ru", "en", ""),
    "wiktionary-ru-vi": ("ru", "vi", ""),
    "wiktionary-it-en": ("it", "en", ""),
    "wiktionary-pt-en": ("pt", "en", ""),
    "wiktionary-th-en": ("th", "en", ""),
    "wiktionary-id-en": ("id", "en", ""),
}

def _dict_pair(entry):
    """(word languages, explanation languages, kind) of a manifest entry."""
    words, explained, kind = _DICT_PAIRS.get(str(entry.get("id") or ""), ("", "", ""))
    words = str(entry.get("from") or words or entry.get("lang") or "")
    return words.split(), str(entry.get("to") or explained).split(), str(entry.get("kind") or kind)
