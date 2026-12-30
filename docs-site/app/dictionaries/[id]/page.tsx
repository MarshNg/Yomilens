import { readFileSync } from "node:fs";
import { join } from "node:path";
import Link from "next/link";
import { notFound } from "next/navigation";
import { ArrowLeft } from "lucide-react";
import { about, dictionaries, languageName, pairName } from "../data";
import Preview from "../preview";

type Props = { params: Promise<{ id: string }> };
type Sample = { entries: { word: string; html: string }[]; css: string; credit: string };

export function generateStaticParams() {
  return dictionaries.map(({ id }) => ({ id }));
}
export const dynamicParams = false;

export async function generateMetadata({ params }: Props) {
  const { id } = await params;
  const dictionary = dictionaries.find((item) => item.id === id);
  return { title: `${dictionary?.title ?? "Dictionary"} | YomiLens`, description: dictionary?.description };
}

/** Text with its web addresses as links. */
function Linked({ children }: { children: string }) {
  return children.split(/(https?:\/\/[^\s()<>,;，。、）]*[^\s()<>,;，。、）.])/).map((part, index) =>
    index % 2 ? <a href={part} key={index}>{part}</a> : part);
}

export default async function DictionaryPage({ params }: Props) {
  const { id } = await params;
  const dictionary = dictionaries.find((item) => item.id === id);
  if (!dictionary) notFound();
  const sample: Sample = JSON.parse(readFileSync(join(process.cwd(), "previews", `${id}.json`), "utf8"));
  const { text, source } = about(dictionary);

  return (
    <div className="page dict-page">
      <header>
        <Link className="back shown" href={`/dictionaries/?lang=${dictionary.group}`}>
          <ArrowLeft size={18} aria-hidden="true" /> {languageName(dictionary.group)} dictionaries
        </Link>
        <h1>{dictionary.title}</h1>
        <p className="dict-pair">{pairName(dictionary)}{dictionary.kind && <span>{dictionary.kind}</span>}</p>
        <p className="summary">{text}</p>
      </header>

      <section className="dict-sample">
        <h2>See inside</h2>
        <Preview id={id} entries={sample.entries} css={sample.css} />
      </section>

      <aside className="dict-side">
        <section className="dict-get">
          <h2>Get this dictionary</h2>
          <p>
            In Anki, open <strong>Tools → YomiLens Settings → Dictionaries</strong>,
            choose <strong>{languageName(dictionary.group)}</strong> and
            click <strong>Download</strong> next to its name.
          </p>
          <p><Link href="/guides/install-dictionary/">Show me how</Link></p>
          <p>
            <a href={dictionary.url}>Download the ZIP</a> ({dictionary.size} MB) to use it in Yomitan or
            import it yourself.
          </p>
        </section>
        <h2>Source and license</h2>
        {source && <p>{source}</p>}
        {sample.credit && <p className="dict-credit"><Linked>{sample.credit}</Linked></p>}
      </aside>
    </div>
  );
}
