"use client";

import { useSyncExternalStore, useState } from "react";
import { Pause, Play } from "lucide-react";
import { asset } from "./asset";

const query = "(prefers-reduced-motion: reduce)";

function subscribe(onChange: () => void) {
  const media = window.matchMedia(query);
  media.addEventListener("change", onChange);
  return () => media.removeEventListener("change", onChange);
}

type Props = {
  file: string;
  size: [number, number];
  caption: string;
};

/** A recording with a pause button. It stays still for people who turned motion off. */
export default function Clip({ file, size, caption }: Props) {
  // The server renders the still picture, so nothing moves before we know the setting.
  const reduceMotion = useSyncExternalStore(subscribe, () => window.matchMedia(query).matches, () => true);
  const [choice, setChoice] = useState<boolean | null>(null);
  const playing = choice ?? !reduceMotion;

  return (
    <figure className="clip">
      <img
        src={asset(`guide-gifs/${file}.${playing ? "gif" : "webp"}`)}
        width={size[0]}
        height={size[1]}
        alt={caption}
      />
      <div className="clip-foot">
        <figcaption>{caption}</figcaption>
        <button type="button" onClick={() => setChoice(!playing)}>
          {playing ? <Pause size={16} aria-hidden="true" /> : <Play size={16} aria-hidden="true" />}
          {playing ? "Pause" : "Play"}
        </button>
      </div>
    </figure>
  );
}
