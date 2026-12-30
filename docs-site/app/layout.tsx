import type { Metadata, Viewport } from "next";
import Link from "next/link";
import "@fontsource-variable/rubik";
import "./globals.css";
import { asset, links } from "./asset";
import SiteTabs from "./site-tabs";

export const metadata: Metadata = {
  title: "YomiLens, a popup dictionary for Anki",
  description:
    "Look up any word while you review in Anki. Short guides with recordings for every YomiLens feature.",
  icons: {
    icon: asset("favicon.svg"),
    shortcut: asset("favicon.svg"),
  },
};

export const viewport: Viewport = {
  colorScheme: "light dark",
  themeColor: [
    { media: "(prefers-color-scheme: light)", color: "#ffb52e" },
    { media: "(prefers-color-scheme: dark)", color: "#1d1b18" },
  ],
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body>
        {/* YomiLens Settings shows a dictionary page in its own window with ?view=anki&theme=dark. */}
        <script
          dangerouslySetInnerHTML={{
            __html: 'var q=new URLSearchParams(location.search);if(q.get("view")==="anki"){document.documentElement.dataset.view="anki";document.documentElement.dataset.theme=q.get("theme")==="dark"?"dark":"light"}',
          }}
        />
        <a className="skip" href="#content">Skip to content</a>
        <header className="site-bar">
          <div className="site-bar-inner">
            <Link className="brand" href="/">
              <img src={asset("favicon.svg")} width={36} height={36} alt="" />
              YomiLens
            </Link>
            <SiteTabs />
            <a className="get" href={links.ankiweb}>Get the add-on</a>
          </div>
        </header>
        <main id="content">{children}</main>
        <footer className="site-footer">
          <div>
            <p>
              YomiLens reads Yomitan and Yomichan dictionaries. Dictionary data
              comes from EDRDG, Jitendex, CC-CEDICT, Open English WordNet,
              LingLook / Phong Phan, Free Vietnamese Dictionary Project,
              LisaanMasry and other open projects.
            </p>
            <p className="footer-links">
              <a href={links.ankiweb}>AnkiWeb</a>
              <Link href="/dictionaries/">Dictionaries</Link>
              <a href={links.github}>GitHub</a>
              <a href={links.issues}>Report a problem</a>
            </p>
          </div>
        </footer>
      </body>
    </html>
  );
}
