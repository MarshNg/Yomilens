"use client";

import { useEffect, useRef, useState } from "react";
import { asset } from "../asset";

type Props = { id: string; entries: { word: string; html: string }[]; css: string };

/** Sample entries, drawn with the popup's own styles and those of the dictionary. */
export default function Preview({ id, entries, css }: Props) {
  const [chosen, setChosen] = useState(0);
  const host = useRef<HTMLDivElement>(null);

  // A shadow root keeps the styles of the popup, the dictionary and this site apart.
  useEffect(() => {
    if (!host.current) return;
    const root = host.current.shadowRoot ?? host.current.attachShadow({ mode: "open" });
    const pictures = asset(`dict-previews/${id}`);
    root.innerHTML = `
      <link rel="stylesheet" href="${asset("dict-previews/popup.css")}">
      <style>
        .popup { background: var(--bg); }
        .wrap { max-width: none; height: auto; max-height: var(--preview-height, min(620px, 75vh)); border-radius: 0; padding: 6px 14px 8px; overflow: auto; }
        .kanji-card { margin: 8px 0; }
        .reading-group:not(:has(.r:not(:empty))) { grid-template-columns: minmax(0, 1fr); }
        a:not([href]) { color: inherit; text-decoration: none; cursor: default; }
      </style>
      <style>.dictionary-reading-section {\n${css.replaceAll("</", "<\\/")}\n}</style>
      <div class="popup"><div class="wrap" tabindex="0" role="region" aria-label="Sample entry">${
        entries[chosen].html.replaceAll("__PICTURES__", pictures)}</div></div>`;

    const dark = window.matchMedia("(prefers-color-scheme: dark)");
    const setTheme = () => {
      const { theme } = document.documentElement.dataset; // set in the preview window inside Anki
      const night = theme ? theme === "dark" : dark.matches;
      root.querySelector(".popup")!.className = `popup theme-yomi_cat${night ? "_night" : ""}`;
    };
    setTheme();
    dark.addEventListener("change", setTheme);

    // Links look up another word. Only the sample words can be opened here.
    root.querySelectorAll<HTMLAnchorElement>('a[href^="?"]').forEach((link) => {
      const word = new URLSearchParams(link.getAttribute("href") ?? "").get("q");
      const index = entries.findIndex((entry) => entry.word === word);
      if (index < 0) link.removeAttribute("href");
      else link.addEventListener("click", (event) => { event.preventDefault(); setChosen(index); });
    });
    return () => dark.removeEventListener("change", setTheme);
  }, [id, entries, css, chosen]);

  return (
    <div className="preview">
      <div className="chips" role="group" aria-label="Sample words">
        {entries.map(({ word }, index) => (
          <button type="button" className="chip" aria-pressed={index === chosen} onClick={() => setChosen(index)} key={word}>
            {word}
          </button>
        ))}
      </div>
      <div className="preview-popup" ref={host} />
    </div>
  );
}
