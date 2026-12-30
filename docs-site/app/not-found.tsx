import Link from "next/link";
import Cat from "./cat";

export default function NotFound() {
  return (
    <div className="page">
      <header className="page-head">
        <div>
          <h1>This page is not here</h1>
          <p>
            A dictionary added today may not have its page yet.
            See <Link href="/dictionaries/">all dictionaries</Link> or <Link href="/guides/">all guides</Link>.
          </p>
        </div>
        <Cat mood="not-found" />
      </header>
    </div>
  );
}
