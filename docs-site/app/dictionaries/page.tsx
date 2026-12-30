import Cat from "../cat";
import { dictionaries } from "./data";
import DictionaryList from "./dictionary-list";

export const metadata = {
  title: "Dictionaries | YomiLens",
  description: "Every free dictionary for YomiLens, with sample entries to read before you download.",
};

export default function Dictionaries() {
  return (
    <div className="page">
      <header className="page-head">
        <div>
          <h1>Dictionaries</h1>
          <p>{dictionaries.length} free dictionaries. Open one to read a few of its entries before you download it.</p>
        </div>
        <Cat mood="found" />
      </header>
      <DictionaryList />
    </div>
  );
}
