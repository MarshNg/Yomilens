"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

const tabs = [
  { href: "/", label: "Home" },
  { href: "/guides/", label: "Guides" },
  { href: "/dictionaries/", label: "Dictionaries" },
];

export default function SiteTabs() {
  const path = usePathname();
  return (
    <nav aria-label="Main">
      {tabs.map(({ href, label }) => {
        const current = href === "/" ? path === "/" : path.startsWith(href.slice(0, -1));
        return <Link href={href} aria-current={current ? "page" : undefined} key={href}>{label}</Link>;
      })}
    </nav>
  );
}
