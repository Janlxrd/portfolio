import type { IconName } from "../_components/dot-icon";

export const siteUrl = process.env.NEXT_PUBLIC_SITE_URL ?? "https://janiqwa.dev";
export const contactEmail = "contact@jano.eu.org";
export const githubUrl = "https://github.com/Janlxrd";
export const birthDate = { year: 2007, month: 7, day: 12 };
export const birthTimeZone = "Europe/Bratislava";

export type Project = {
  name: string;
  description: string;
  icon: IconName;
  href: string;
};

export const projects: Project[] = [
  {
    name: "Vantix",
    description: "Discord bot for moderation, tickets and giveaways",
    icon: "ticket",
    href: "https://vantix.top"
  },
  {
    name: "Oxide",
    description: "Fast Windows app for Nuvio, written in Rust",
    icon: "play",
    href: `${githubUrl}/Oxide`
  },
  {
    name: "network-scanner",
    description: "Finds every device on your home network",
    icon: "net",
    href: `${githubUrl}/network-scanner`
  },
  {
    name: "nsbox",
    description: "Runs code you don't trust, in 13 languages. Rewritten from Python to Rust",
    icon: "box",
    href: `${githubUrl}/nsbox`
  },
  {
    name: "homarr-custom-widgets",
    description: "Widgets for my home dashboard",
    icon: "sun",
    href: `${githubUrl}/homarr-custom-widgets`
  }
];

export const oldProjects: Project[] = [
  {
    name: "ducky-vbs-rickroll",
    description: "USB prank that rickrolls you on repeat",
    icon: "duck",
    href: `${githubUrl}/ducky-vbs-rickroll`
  },
  {
    name: "CrapBot",
    description: "Minecraft bot, poorly built",
    icon: "face",
    href: `${githubUrl}/CrapBot`
  }
];

export function getCurrentAge(): number {
  const parts = new Intl.DateTimeFormat("en-US", {
    timeZone: birthTimeZone,
    year: "numeric",
    month: "numeric",
    day: "numeric"
  }).formatToParts(new Date());

  const year = Number(parts.find((part) => part.type === "year")?.value);
  const month = Number(parts.find((part) => part.type === "month")?.value);
  const day = Number(parts.find((part) => part.type === "day")?.value);

  let age = year - birthDate.year;

  if (month < birthDate.month || (month === birthDate.month && day < birthDate.day)) {
    age -= 1;
  }

  return age;
}
