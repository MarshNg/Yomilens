"use client";

import { useState } from "react";
import Link from "next/link";
import { asset } from "./asset";
import type { Guide } from "./guides-data";

/** A guide in the list. The still picture plays while you point at it. */
export default function GuideTile({ guide }: { guide: Guide }) {
  const [active, setActive] = useState(false);
  const { file, size } = guide.clips[0];
  const start = () => {
    if (!window.matchMedia("(prefers-reduced-motion: reduce)").matches) setActive(true);
  };
  const stop = () => setActive(false);

  return (
    <Link
      className="tile"
      href={`/guides/${guide.id}/`}
      onPointerEnter={(event) => event.pointerType === "mouse" && start()}
      onPointerLeave={stop}
      onFocus={start}
      onBlur={stop}
    >
      <img
        src={asset(`guide-gifs/${file}.${active ? "gif" : "webp"}`)}
        width={size[0]}
        height={size[1]}
        alt=""
        loading="lazy"
      />
      <h3>{guide.title}</h3>
      <p>{guide.summary}</p>
    </Link>
  );
}
