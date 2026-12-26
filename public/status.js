const PROJECTS = [
  ["Plateforme et démo", "dimitricl/plateforme-gitops"],
  ["Cette page", "dimitricl/gitops-etat"],
];
const RESULTS = {
  success: ["Réussis", "ok"], failure: ["Échoués", "bad"], timed_out: ["Trop longs, arrêtés", "bad"], cancelled: ["Annulés", "wait"],
};

async function github(path) {
  const response = await fetch(`https://api.github.com/repos/${path}`);
  if (response.status === 403 || response.status === 429) throw new Error("limite de lectures GitHub atteinte, réessaie dans une heure");
  if (!response.ok) throw new Error(`GitHub répond ${response.status}`);
  return response.json();
}

// textContent only: nothing that comes from GitHub is ever read as HTML.
function element(tag, text, properties = {}) {
  return Object.assign(document.createElement(tag), {textContent: text}, properties);
}

function row(list, label, ...values) {
  const value = element("dd", "");
  value.append(...values);
  list.append(element("dt", label), value);
}

const date = (text) => new Date(text).toLocaleString("fr-FR", {dateStyle: "long", timeStyle: "short"});

async function show([title, repository]) {
  const list = element("dl", "");
  const section = element("section", "");
  section.append(element("h2", title), list);
  document.getElementById("projects").append(section);
  try {
    const [[commit], {workflow_runs: [run]}] = await Promise.all([
      github(`${repository}/commits?sha=production&per_page=1`),
      github(`${repository}/actions/runs?branch=main&per_page=1`),
    ]);
    const sha = commit.commit.message.match(/^Deploy ([0-9a-f]{40})$/)?.[1] ?? commit.sha;
    row(list, "Version publiée", element("a", sha.slice(0, 7), {href: `https://github.com/${repository}/commit/${sha}`}));
    row(list, "Publiée le", date(commit.commit.committer.date));
    const [text, className] = run.status === "completed" ? RESULTS[run.conclusion] ?? [run.conclusion, "wait"] : ["En cours", "wait"];
    row(list, "Derniers contrôles", element("span", text, {className}), ` le ${date(run.updated_at)}`);
  } catch (error) {
    row(list, "Indisponible", error.message);
  }
}

PROJECTS.forEach(show);
fetch("version").then((response) => response.text()).then((sha) => {
  document.getElementById("version").textContent = sha.slice(0, 7);
});
