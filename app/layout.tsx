import "@fontsource/press-start-2p";
import "./globals.css";

import type { Metadata, Viewport } from "next";
import { Geist } from "next/font/google";
import type { ReactNode } from "react";

import { birthTimeZone, siteUrl } from "./_lib/content";

const sans = Geist({
  subsets: ["latin"],
  variable: "--font-sans",
  display: "swap"
});

const siteTitle = "Jan's Portfolio";
const siteDescription = "I'm Jan, a student from Slovakia who writes code, mostly back-end. My projects and how to reach me.";

export const metadata: Metadata = {
  metadataBase: new URL(siteUrl),
  title: siteTitle,
  description: siteDescription,
  openGraph: {
    type: "website",
    url: "/",
    siteName: siteTitle,
    title: siteTitle,
    description: siteDescription,
    locale: "en_US"
  },
  twitter: {
    card: "summary_large_image",
    title: siteTitle,
    description: siteDescription
  },
  icons: {
    icon: "/icon.png",
    shortcut: "/icon.png",
    apple: "/icon.png"
  }
};

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  viewportFit: "cover",
  themeColor: "#2b1622"
};

const roomScript = `if(new Date().toLocaleDateString("en-US",{timeZone:"${birthTimeZone}",weekday:"short"})[0]==="S")document.documentElement.dataset.room="day"`;

type RootLayoutProps = {
  children: ReactNode;
};

export default function RootLayout({ children }: RootLayoutProps) {
  return (
    <html lang="en" className={sans.variable} suppressHydrationWarning>
      <body>
        <script dangerouslySetInnerHTML={{ __html: roomScript }} />
        {children}
      </body>
    </html>
  );
}
