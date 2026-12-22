import { Room } from "./_components/room";
import { contactEmail, getCurrentAge, getRoomItems, githubUrl, projects } from "./_lib/content";

export const revalidate = 86400;

export default function Home() {
  return (
    <main>
      <div className="stage">
        <header className="topbar">
          <h1>Jan</h1>
          <nav aria-label="Main">
            <a href="#projects">projects</a>
            <a href={githubUrl}>github</a>
          </nav>
        </header>
        <Room items={getRoomItems(getCurrentAge())} />
      </div>

      <div className="list-page">
        <section id="projects">
          <h2>Same stuff, as a list</h2>
          <ul className="project-list">
            {projects.map((project) => (
              <li key={project.name}>
                <a href={project.href}>
                  <span className="project-name">{project.name}</span>
                  <span>{project.description}</span>
                  <span className="project-language">{project.language}</span>
                </a>
              </li>
            ))}
          </ul>
        </section>

        <footer>
          <p>
            I mostly use Python, TypeScript, Express, PostgreSQL, Prisma, Redis and Docker. I speak
            Slovak and English, plus a little Spanish and German.
          </p>
          <a href={`mailto:${contactEmail}`}>{contactEmail}</a>
        </footer>
      </div>
    </main>
  );
}
