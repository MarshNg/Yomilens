"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { asset } from "../asset";
import { about, dictionaries, languageName, pairName, sortLanguages, subjects, type Dictionary } from "./data";

const groups = sortLanguages(dictionaries.map(({ group }) => group));
const languageGroups = groups.filter((code) => !subjects.includes(code));
const subjectGroups = groups.filter((code) => subjects.includes(code));
const plain = (text: string) => text.normalize("NFD").replace(/\p{M}/gu, "").replace(/[đĐ]/g, "d").toLowerCase();
const searchable = new Map(dictionaries.map((dictionary) => [
  dictionary.id,
  plain([dictionary.title, dictionary.description, pairName(dictionary), dictionary.kind].join(" ")),
]));

function Card({ dictionary }: { dictionary: Dictionary }) {
  return (
    <Link className="dict-card" href={`/dictionaries/${dictionary.id}/`}>
      <div>
        <p className="dict-pair">{pairName(dictionary)}{dictionary.kind && <span>{dictionary.kind}</span>}</p>
        <h3>{dictionary.title}</h3>
        <p className="dict-about">{about(dictionary).text}</p>
        <p className="dict-words">{dictionary.words.slice(0, 4).join(" · ")}</p>
      </div>
      {dictionary.picture && (
        <img src={asset(`dict-previews/${dictionary.id}/${dictionary.picture}`)} alt="" loading="lazy" />
      )}
    </Link>
  );
}

export default function DictionaryList() {
  const [group, setGroup] = useState("");
  const [explained, setExplained] = useState("");
  const [search, setSearch] = useState("");

  // The filters are part of the address, so that a filtered list can be shared.
  useEffect(() => {
    const query = new URLSearchParams(window.location.search);
    const wanted = query.get("lang") ?? "";
    // eslint-disable-next-line react-hooks/set-state-in-effect -- the address is only known in the browser
    if (groups.includes(wanted)) setGroup(wanted);
    setExplained(query.get("to") ?? "");
  }, []);

  function choose(nextGroup: string, nextExplained: string) {
    setGroup(nextGroup);
    setExplained(nextExplained);
    const query = new URLSearchParams();
    if (nextGroup) query.set("lang", nextGroup);
    if (nextExplained) query.set("to", nextExplained);
    window.history.replaceState(window.history.state, "", query.size ? `?${query}` : window.location.pathname);
  }

  const inGroup = dictionaries.filter((dictionary) => !group || dictionary.group === group);
  const languages = sortLanguages(inGroup.flatMap(({ to }) => to));
  const wanted = languages.includes(explained) ? explained : "";
  const terms = plain(search).split(/\s+/).filter(Boolean);
  const shown = inGroup.filter((dictionary) =>
    // A dictionary without explanations, such as pitch accent, suits everyone.
    (!wanted || !dictionary.to.length || dictionary.to.includes(wanted))
    && terms.every((term) => searchable.get(dictionary.id)?.includes(term)));

  return (
    <>
      <div className="dict-filters">
        {[{ label: "Languages", codes: ["", ...languageGroups] }, { label: "Subjects", codes: subjectGroups }].map(({ label, codes }) => (
          <div className="chips" role="group" aria-label={label} key={label}>
            {codes.map((code) => (
              <button type="button" className="chip" aria-pressed={group === code} onClick={() => choose(code, explained)} key={code}>
                {code ? languageName(code) : "All"}
              </button>
            ))}
          </div>
        ))}
        <div className="dict-fields">
          <label>
            Explained in
            <select value={wanted} onChange={(event) => choose(group, event.target.value)}>
              <option value="">Any language</option>
              {languages.map((code) => <option value={code} key={code}>{languageName(code)}</option>)}
            </select>
          </label>
          <label>
            Search
            <input type="search" value={search} onChange={(event) => setSearch(event.target.value)} />
          </label>
          <p role="status">{shown.length} {shown.length === 1 ? "dictionary" : "dictionaries"}</p>
        </div>
      </div>

      {groups.map((code) => {
        const cards = shown.filter((dictionary) => dictionary.group === code);
        return cards.length > 0 && (
          <section className="dict-group" key={code}>
            <h2>{languageName(code)}</h2>
            <div className="dict-cards">
              {cards.map((dictionary) => <Card dictionary={dictionary} key={dictionary.id} />)}
            </div>
          </section>
        );
      })}
      {!shown.length && <p className="dict-none">No dictionary matches. Clear the search or choose another section.</p>}
    </>
  );
}
