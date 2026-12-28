import { asset } from "./asset";

/** One of the drawings in public/cat. Decorative, so it has no alt text. */
export default function Cat({ mood, className = "" }: { mood: string; className?: string }) {
  return <img className={`cat ${className}`} src={asset(`cat/${mood}.svg`)} alt="" />;
}
