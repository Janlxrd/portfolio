import { DotIcon } from "./_components/dot-icon";
import { SpinningJ } from "./_components/spinning-j";
import { contactEmail, getCurrentAge, githubUrl, oldProjects, projects, type Project } from "./_lib/content";

export const revalidate = 86400;

function ProjectList({ title, items }: { title: string; items: Project[] }) {
  return (
    <section>
      <h2>{title}</h2>
      <ul className="projects">
        {items.map((project) => (
          <li key={project.name}>
            <a href={project.href}>
              <DotIcon name={project.icon} />
              <span>
                <strong>{project.name}</strong>
                <i aria-hidden="true">/</i>
                {project.description}
              </span>
            </a>
          </li>
        ))}
      </ul>
    </section>
  );
}

export default function Home() {
  return (
    <main>
      <SpinningJ />
      <h1>
        Hey, I&apos;m <strong>Jan</strong>. I&apos;m {getCurrentAge()}, from <strong>Slovakia</strong> and still in
        school. I mostly do <strong>back-end</strong>, and <strong>Python</strong> is my favorite.
      </h1>
      <p className="links">
        <a href={`mailto:${contactEmail}`}>Email</a>
        <a href={githubUrl}>GitHub</a>
      </p>
      <ProjectList title="Projects" items={projects} />
      <ProjectList title="Old stuff" items={oldProjects} />
    </main>
  );
}
