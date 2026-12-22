export const siteUrl = process.env.NEXT_PUBLIC_SITE_URL ?? "https://jano.eu.org";
export const contactEmail = "contact@jano.eu.org";
export const githubUrl = "https://github.com/Janlxrd";
export const birthDate = { year: 2007, month: 7, day: 12 };
export const birthTimeZone = "Europe/Bratislava";

export type RoomAction = { label: string; href: string } | { label: string; copy: string };

export type RoomItem = {
  id: string;
  label: string;
  title: string;
  text: string;
  box: [x: number, y: number, width: number, height: number];
  actions: RoomAction[];
};

export type Project = {
  name: string;
  description: string;
  language: string;
  href: string;
};

export function getRoomItems(age: number): RoomItem[] {
  return [
    {
      id: "vantix",
      label: "Vantix",
      title: "Vantix",
      text: "My Discord bot. Moderation, tickets, giveaways and role menus.",
      box: [198, 90, 79, 55],
      actions: [
        { label: "vantix.top", href: "https://vantix.top" },
        {
          label: "invite bot",
          href: "https://discord.com/oauth2/authorize?client_id=1495397495868756058&scope=bot+applications.commands&integration_type=0&permissions=1237219405014"
        }
      ]
    },
    {
      id: "about",
      label: "about",
      title: "About me",
      text: `I'm ${age}, from Slovakia and still in school. I mostly do back-end, and Python is my favorite.`,
      box: [120, 172, 29, 45],
      actions: [{ label: "github", href: githubUrl }]
    },
    {
      id: "email",
      label: "email",
      title: "Say hi",
      text: "Got a question, an idea, or found a bug in Vantix? Just send me an email.",
      box: [147, 46, 47, 37],
      actions: [
        { label: "email me", href: `mailto:${contactEmail}` },
        { label: "copy email", copy: contactEmail }
      ]
    },
    {
      id: "scanner",
      label: "scanner",
      title: "network-scanner",
      text: "A Windows app that finds every device on your home network and draws a map of it.",
      box: [226, 40, 65, 32],
      actions: [{ label: "code", href: `${githubUrl}/network-scanner` }]
    },
    {
      id: "old-stuff",
      label: "old stuff",
      title: "Old stuff",
      text: "A Minecraft bot, a Kahoot bot and a rubber ducky rickroll. My own README calls CrapBot \"poorly built\".",
      box: [322, 40, 87, 83],
      actions: [
        { label: "crapbot", href: `${githubUrl}/CrapBot` },
        { label: "the rest", href: `${githubUrl}?tab=repositories` }
      ]
    },
    {
      id: "nsbox",
      label: "nsbox",
      title: "nsbox",
      text: "Runs Python and Node code in a locked sandbox. Based on snekbox by Python Discord.",
      box: [326, 178, 67, 39],
      actions: [{ label: "code", href: `${githubUrl}/nsbox` }]
    },
    {
      id: "homelab",
      label: "homelab",
      title: "homarr-custom-widgets",
      text: "Widgets for my home dashboard: sunrise and sunset, and how the server is doing.",
      box: [420, 96, 51, 121],
      actions: [{ label: "code", href: `${githubUrl}/homarr-custom-widgets` }]
    }
  ];
}

export const projects: Project[] = [
  {
    name: "Vantix",
    description: "Discord bot with moderation, tickets, giveaways and role menus.",
    language: "TypeScript",
    href: "https://vantix.top"
  },
  {
    name: "nsbox",
    description: "Runs Python and Node code in a sandbox. Based on snekbox.",
    language: "Python",
    href: `${githubUrl}/nsbox`
  },
  {
    name: "network-scanner",
    description: "Windows app that lists every device on your network.",
    language: "C#",
    href: `${githubUrl}/network-scanner`
  },
  {
    name: "homarr-custom-widgets",
    description: "Sunrise, ping and server widgets for my home dashboard.",
    language: "JavaScript",
    href: `${githubUrl}/homarr-custom-widgets`
  },
  {
    name: "CrapBot",
    description: "Minecraft bot from 2021. The README says \"poorly built\".",
    language: "JavaScript",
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
