"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

const tabs = [
  { href: "/", label: "Home" },
  { href: "/guides/", label: "Guides" },
];

export default function SiteTabs() {
  const path = usePathname();
  return (
    <nav aria-label="Main">
      {tabs.map(({ href, label }) => {
        const current = href === "/" ? path === "/" : path.startsWith("/guides");
        return <Link href={href} aria-current={current ? "page" : undefined} key={href}>{label}</Link>;
      })}
    </nav>
  );
}
