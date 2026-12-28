import Cat from "../cat";
import GuideGroups from "../guide-groups";

export const metadata = { title: "Guides | YomiLens" };

export default function Guides() {
  return (
    <div className="page">
      <header className="page-head">
        <div>
          <h1>Guides</h1>
          <p>Each guide is a short recording and three steps.</p>
        </div>
        <Cat mood="reading" />
      </header>
      <GuideGroups />
    </div>
  );
}
