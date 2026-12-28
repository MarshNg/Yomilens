import GuideTile from "./guide-tile";
import { groups } from "./guides-data";

export default function GuideGroups() {
  return groups.map((group) => (
    <section className="group" key={group.title}>
      <h2>{group.title}</h2>
      <p className="group-note">{group.note}</p>
      <div className="tiles">
        {group.guides.map((guide) => <GuideTile guide={guide} key={guide.id} />)}
      </div>
    </section>
  ));
}
