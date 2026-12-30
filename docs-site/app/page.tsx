import Link from "next/link";
import { links } from "./asset";
import Cat from "./cat";
import Clip from "./clip";
import GuideGroups from "./guide-groups";
import RichText from "./rich-text";

const quickStart = [
  "Install YomiLens from AnkiWeb and restart Anki.",
  "Open **Tools → YomiLens Settings → Dictionaries**. Choose your language and click **Download**.",
  "Restart Anki, then select a word on any card.",
];

const problems = [
  {
    title: "No popup appears",
    text: "Open **General** in the settings and check that your language is ticked. If a **Trigger key** is set, press it while you select the text.",
  },
  {
    title: "The popup says Not found",
    text: "Download a dictionary for that language, then restart Anki. To look up single kanji, install **KANJIDIC** as well.",
  },
  {
    title: "A new dictionary does not show up",
    text: "Restart Anki after you download, import, delete or turn off a dictionary.",
  },
  {
    title: "The wrong language is read aloud",
    text: "Open **Web & Audio** and find your dictionary under **Language for each dictionary**. Click **Refresh** if it is not in the list.",
  },
];

export default function Home() {
  return (
    <div className="page">
      <header className="hero">
        <div>
          <h1>Look up any word without leaving your card</h1>
          <p>
            YomiLens is a popup dictionary for Anki. Select a word while you
            review and read its meaning, hear it, or turn it into a new card.
          </p>
          <div className="actions">
            <a className="button" href={links.ankiweb}>Get it on AnkiWeb</a>
            <Link className="button quiet" href="/guides/">See the guides</Link>
          </div>
        </div>
        <div className="hero-clip">
          <Cat mood="searching" />
          <Clip file="popup-lookup" size={[880, 660]} caption="Selecting a Japanese verb during a review." />
        </div>
      </header>

      <section className="start" id="start">
        <h2>Set it up</h2>
        <ol className="steps">
          {quickStart.map((step) => <li key={step}><RichText>{step}</RichText></li>)}
        </ol>
        <p>
          There are free dictionaries for many languages, and for medicine and
          tarot. <Link href="/dictionaries/">See them all and look inside</Link>.
        </p>
      </section>

      <GuideGroups />

      <section className="problems" id="troubleshooting">
        <div className="problems-head">
          <h2>If something does not work</h2>
          <Cat mood="not-found" />
        </div>
        <dl>
          {problems.map(({ title, text }) => (
            <div key={title}>
              <dt>{title}</dt>
              <dd><RichText>{text}</RichText></dd>
            </div>
          ))}
        </dl>
        <p>Still stuck? <a href={links.issues}>Tell us on GitHub</a>.</p>
      </section>
    </div>
  );
}
