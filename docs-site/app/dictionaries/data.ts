import index from "../../previews/index.json";

/** One dictionary, as scripts/build_previews.py writes it. */
export type Dictionary = {
  id: string;
  title: string;
  description: string;
  /** Megabytes. */
  size: number;
  url: string;
  /** Language or subject, as in YomiLens Settings. */
  group: string;
  from: string[];
  to: string[];
  /** What it holds when that is not ordinary words, such as "Pictures". */
  kind: string;
  words: string[];
  picture: string | null;
  updated: string;
};

/** Names and order of the groups in YomiLens Settings, then languages used only for meanings. */
const names: Record<string, string> = {
  ja: "Japanese",
  zh: "Chinese",
  en: "English",
  ko: "Korean",
  es: "Spanish",
  fr: "French",
  de: "German",
  it: "Italian",
  pt: "Portuguese",
  ru: "Russian",
  th: "Thai",
  id: "Indonesian",
  vi: "Vietnamese",
  grc: "Ancient Greek",
  latin: "Latin",
  fa: "Persian",
  hindi: "Hindi",
  sanskrit: "Sanskrit",
  medicine: "Medicine",
  science: "Science",
  humanities: "Humanities",
  astrology: "Astrology",
  divination: "Divination",
  tarot: "Tarot",
  arabic: "Arabic",
  mongolian: "Mongolian",
};
const order = Object.keys(names);
/** Groups that are not a language. */
export const subjects = ["medicine", "science", "humanities", "astrology", "divination", "tarot"];
const place = (code: string) => (order.includes(code) ? order.indexOf(code) : order.length);

export const languageName = (code: string) => names[code] ?? code.charAt(0).toUpperCase() + code.slice(1);

export const sortLanguages = (codes: Iterable<string>) => [...new Set(codes)].sort((a, b) => place(a) - place(b));

/** Every dictionary, group by group. */
export const dictionaries = (index as Dictionary[])
  .map((dictionary, position) => ({ dictionary, position }))
  .sort((a, b) => place(a.dictionary.group) - place(b.dictionary.group) || a.position - b.position)
  .map(({ dictionary }) => dictionary);

/** "Japanese → English", or "Chinese ↔ English" when it can be searched in both. */
export function pairName({ from, to }: Dictionary) {
  const left = from.map(languageName);
  if (from.length > 1 && from.length === to.length && from.every((code) => to.includes(code))) return left.join(" ↔ ");
  return left.join(" / ") + (to.length ? ` → ${to.map(languageName).join(" / ")}` : "");
}

/** The description without the source and licence that follow the last dash. */
export function about({ description }: Dictionary) {
  const dash = description.lastIndexOf(" — ");
  return dash > 0 ? { text: description.slice(0, dash), source: description.slice(dash + 3) } : { text: description, source: "" };
}
