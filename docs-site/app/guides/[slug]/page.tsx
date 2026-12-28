import Link from "next/link";
import { notFound } from "next/navigation";
import { ArrowLeft, ArrowRight } from "lucide-react";
import Cat from "../../cat";
import Clip from "../../clip";
import { groups, guides } from "../../guides-data";
import RichText from "../../rich-text";

type Props = { params: Promise<{ slug: string }> };

export function generateStaticParams() {
  return guides.map((guide) => ({ slug: guide.id }));
}
export const dynamicParams = false;

export async function generateMetadata({ params }: Props) {
  const { slug } = await params;
  const guide = guides.find(({ id }) => id === slug);
  return { title: `${guide?.title ?? "Guide"} | YomiLens`, description: guide?.summary };
}

const cssExample = `/* Larger definitions */
.reading-definitions .g {
  font-size: 18px;
  line-height: 1.6;
}`;

export default async function GuidePage({ params }: Props) {
  const { slug } = await params;
  const index = guides.findIndex((guide) => guide.id === slug);
  if (index < 0) notFound();
  const guide = guides[index];
  const previous = guides[index - 1];
  const next = guides[index + 1];

  return (
    <div className="page guide-layout">
      <nav className="guide-list" aria-label="All guides">
        {groups.map((group) => (
          <div key={group.title}>
            <h2>{group.title}</h2>
            <ul>
              {group.guides.map(({ id, title }) => (
                <li key={id}>
                  <Link href={`/guides/${id}/`} aria-current={id === slug ? "page" : undefined}>{title}</Link>
                </li>
              ))}
            </ul>
          </div>
        ))}
      </nav>

      <article className="guide">
        <Link className="back" href="/guides/"><ArrowLeft size={18} aria-hidden="true" /> All guides</Link>
        <h1>{guide.title}</h1>
        <p className="summary">{guide.summary}</p>

        {guide.clips.map((clip) => <Clip {...clip} key={clip.file} />)}

        {guide.path && (
          <p className="where">
            <span>In Anki:</span>
            {["Tools", "YomiLens Settings", ...guide.path].map((name) => <b key={name}>{name}</b>)}
          </p>
        )}

        <ol className="steps">
          {guide.steps.map((step) => <li key={step}><RichText>{step}</RichText></li>)}
        </ol>

        {slug === "frequency" && (
          <p>
            <a href="https://github.com/MarvNC/yomitan-dictionaries">Find frequency dictionaries for Yomitan</a>.
            Check the license of a dictionary before you share it.
          </p>
        )}
        {slug === "custom-css" && <pre><code>{cssExample}</code></pre>}

        {guide.tip && (
          <aside className="tip">
            <Cat mood={guide.cat} />
            <p><RichText>{guide.tip}</RichText></p>
          </aside>
        )}

        <nav className="pager" aria-label="Previous and next guide">
          {previous && (
            <Link href={`/guides/${previous.id}/`}><ArrowLeft size={18} aria-hidden="true" />{previous.title}</Link>
          )}
          {next && (
            <Link className="next" href={`/guides/${next.id}/`}>
              {next.title}<ArrowRight size={18} aria-hidden="true" />
            </Link>
          )}
        </nav>
      </article>
    </div>
  );
}
