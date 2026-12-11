import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Curation Atlas — GitHub policy intelligence",
  description: "Map repository policy drift, trace agent-change signals, compare curation methods, and inspect every score's evidence.",
  icons: { icon: "/favicon.svg", shortcut: "/favicon.svg" },
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="en"><head>
        <link rel="stylesheet" href="/szl-space-hologram.css" data-szl-space-holo-v2="style" />
      </head>
      <body className="antialiased">{children}        <script src="/szl-space-hologram.js" data-szl-space-slug="curation-atlas" defer data-szl-space-holo-v2="script"></script>
</body></html>;
}
