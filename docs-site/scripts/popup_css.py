# -*- coding: utf-8 -*-
"""Make public/dict-previews/popup.css from the add-on's popup_iframe.html.

Keeps the rules for dictionary entries in the two cat themes, and makes them fit the shadow
root of the previews. Run again when the popup changes:

  python3 scripts/popup_css.py path/to/popup_iframe.html
"""
import pathlib
import re
import sys

OTHER_PARTS = re.compile(
    r"\.(online-|decomp-|kanji-(writer|related|alive|decomp|stroke)|hz|yomilens-sidebar|examples?\b|sample-words|word-"
    r"|term-(action|anki)|navbtn|tab\b|tabs\b|tab-|setup-empty|lookup-|panel|not-in-dictionary|theme-(?!yomi_cat))|#yomi-|#kanji-|\[data-(online|popup)-")


def rules(css):
    """The top-level rules, as (selector, body)."""
    depth = start = 0
    selector = ""
    for index, char in enumerate(css):
        if char == "{":
            if not depth:
                selector, start = css[start:index].strip(), index + 1
            depth += 1
        elif char == "}":
            depth -= 1
            if not depth:
                yield selector, css[start:index].strip()
                start = index + 1


def split(selector):
    """Selectors between the commas that are not inside brackets."""
    return [part.strip() for part in re.split(r",(?![^(]*\))", selector)]


def main():
    page = pathlib.Path(sys.argv[1]).read_text("utf-8")
    css = re.sub(r"/\*.*?\*/", "", re.search(r"<style>(.*?)</style>", page, re.S).group(1), flags=re.S)
    out = ["/* Made by scripts/popup_css.py from the add-on's popup. Do not edit. */"]
    for selector, body in rules(css):
        if selector.startswith("@"):
            continue
        kept = [part for part in split(selector) if not OTHER_PARTS.search(part)]
        if not kept:
            continue
        selector = ", ".join(dict.fromkeys(
            ".popup" if part in ("html", "body", ":root") else re.sub(r"\bbody(?=[.:])", ".popup", part) for part in kept))
        out.append(f"{selector} {{ {re.sub(chr(10) + r'\s*', ' ', body)} }}")
    target = pathlib.Path(__file__).resolve().parent.parent / "public" / "dict-previews" / "popup.css"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"{len(out) - 1} rules")


if __name__ == "__main__":
    main()
