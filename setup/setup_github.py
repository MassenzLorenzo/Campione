#!/usr/bin/env python3
"""
Crea su GitHub tutto il necessario per lo sviluppo del prototipo di Campione:
etichette, milestone (una per sprint), issue dal backlog e un GitHub Project
con i campi Priorità, Dimensione, Sprint, Step e Area.

Requisiti: GitHub CLI (gh) con accesso al repo e permesso "project":
    gh auth login
    gh auth refresh -s project

Uso:
    python3 setup/setup_github.py --repo ORG/campione --dry-run   # mostra cosa farebbe
    python3 setup/setup_github.py --repo ORG/campione --start 2026-12-14 \\
        --salta 2026-12-21,2026-12-28                              # pausa di Natale

Si può rilanciare: salta etichette, milestone, issue e campi che esistono già
(le issue si riconoscono dall'id all'inizio del titolo, es. "INF-01 ·").
Solo libreria standard di Python 3.9+.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
BACKLOG = HERE / "backlog.json"

PRIORITY_COLORS = {"P0": "b60205", "P1": "fbca04", "P2": "c5def5"}
PRIORITY_DESC = {
    "P0": "Serve per la demo: si fa anche se il team è ridotto",
    "P1": "Importante: si fa se c'è capacità",
    "P2": "Utile: si taglia per primo",
}
AREA_COLOR = "1d76db"
TYPE_COLOR = "5319e7"
STEP_COLOR = "0e8a16"
GOOD_FIRST = ("buon primo task", "7057ff", "Autocontenuta: adatta a chi entra ora nel team")
SIZE_DESC = {"S": "S (≤ mezza giornata)", "M": "M (circa 1 giornata)", "L": "L (2–3 giornate)"}


class GH:
    def __init__(self, dry_run: bool):
        self.dry_run = dry_run
        self._fake = 1000

    def run(self, args: list[str], *, mutating: bool, parse_json: bool = False):
        cmd = ["gh", *args]
        if self.dry_run and mutating:
            print("  [dry-run]", " ".join(_short(a) for a in cmd))
            return None
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if res.returncode != 0:
            raise RuntimeError(f"Comando fallito: {' '.join(cmd)}\n{res.stderr.strip()}")
        out = res.stdout.strip()
        return json.loads(out) if parse_json and out else out

    def fake_id(self) -> int:
        self._fake += 1
        return self._fake


def _short(a: str) -> str:
    a = a.replace("\n", " ")
    return (a[:70] + "…") if len(a) > 70 else a


def load_backlog() -> dict:
    data = json.loads(BACKLOG.read_text(encoding="utf-8"))
    ids = [i["id"] for i in data["issues"]]
    if len(ids) != len(set(ids)):
        sys.exit("Errore: id duplicati nel backlog")
    known = set(ids)
    for i in data["issues"]:
        if not i.get("prompt", "").strip():
            sys.exit(f"Errore: {i['id']} non ha il prompt per Claude Code")
        if "```" in i["prompt"]:
            sys.exit(f"Errore: il prompt di {i['id']} contiene ``` e romperebbe il blocco di codice")
        for d in i["depends"]:
            if d not in known:
                sys.exit(f"Errore: {i['id']} dipende da {d}, che non esiste")
    return data


def topo_order(issues: list[dict]) -> list[dict]:
    """Ordina le issue così che ogni dipendenza venga creata prima."""
    by_id = {i["id"]: i for i in issues}
    done: set[str] = set()
    visiting: set[str] = set()
    order: list[dict] = []

    def visit(iid: str):
        if iid in done:
            return
        if iid in visiting:
            sys.exit(f"Errore: dipendenza circolare su {iid}")
        visiting.add(iid)
        for d in by_id[iid]["depends"]:
            visit(d)
        visiting.discard(iid)
        done.add(iid)
        order.append(by_id[iid])

    # Prima per sprint, poi nell'ordine del file: le issue si leggono in ordine sensato.
    for i in sorted(issues, key=lambda x: x["sprint"]):
        visit(i["id"])
    return order


def issue_title(i: dict) -> str:
    return f"{i['id']} · {i['title']}"


def issue_labels(i: dict) -> list[str]:
    labels = [i["priority"], f"area: {i['area']}", f"tipo: {i['type']}", f"step: {i['step']}"]
    if i.get("good_first"):
        labels.append(GOOD_FIRST[0])
    return labels


REVIEWER = "Lorenzo"


def branch_name(i: dict) -> str:
    """Branch suggerito: id + prime parole del titolo, solo ascii."""
    import re
    import unicodedata
    t = unicodedata.normalize("NFKD", i["title"]).encode("ascii", "ignore").decode().lower()
    words = [w for w in re.split(r"[^a-z0-9]+", t) if w and len(w) > 2][:4]
    return "-".join([i["id"].lower(), *words])


def claude_prompt(i: dict, number: int | None) -> str:
    ref = f"issue #{number}" if number else "questa issue"
    view = f"`gh issue view {number}`" if number else "`gh issue view <numero>`"
    closes = f"Chiude #{number}" if number else "Chiude #<numero>"
    return "\n".join([
        f"Lavora sulla task {i['id']} · {i['title']} ({ref}).",
        "",
        "Prima di iniziare:",
        f"1. Leggi CLAUDE.md, poi la issue con {view} e le issue da cui dipende.",
        f"2. Aggiorna main (git pull) e crea il branch `{branch_name(i)}`.",
        "3. Proponimi un piano in pochi punti e aspetta il mio ok prima di scrivere codice.",
        "",
        "Cosa fare:",
        i["prompt"],
        "",
        "Quando hai finito:",
        "- Esegui lint e test e correggi gli errori, poi esegui /prepara-review.",
        "- Controlla uno per uno i criteri \"Fatto quando\" della issue e dimmi quali sono soddisfatti.",
        f"- Fai commit piccoli e apri una PR in bozza con titolo `{i['id']} · {i['title']}`, "
        f"\"{closes}\" nel corpo e una sezione \"Come provarlo\". La review la fa {REVIEWER}.",
        "- Non modificare file che non servono a questa task.",
    ])


def issue_body(i: dict, numbers: dict[str, int], titles: dict[str, str], self_number: int | None = None) -> str:
    lines = ["## Contesto", i["context"], "", "## Cosa fare"]
    lines += [f"- [ ] {t}" for t in i["todo"]]
    lines += ["", "## Fatto quando"]
    lines += [f"- [ ] {t}" for t in i["done"]]
    lines += [f"- [ ] PR approvata da {REVIEWER} e CI verde", ""]
    if i["depends"]:
        lines.append("## Dipende da")
        for d in i["depends"]:
            ref = f"#{numbers[d]}" if d in numbers else d
            lines.append(f"- {ref} — {titles[d]}")
        lines.append("")
    lines += ["## Prompt per Claude Code",
              (f"Apri Claude Code nella cartella del repo e scrivi `/lavora-issue {self_number}`, "
               "oppure copia e incolla il blocco qui sotto." if self_number else
               "Apri Claude Code nella cartella del repo e scrivi `/lavora-issue <numero>`, "
               "oppure copia e incolla il blocco qui sotto."),
              "", "```text", claude_prompt(i, self_number), "```", ""]
    lines.append("---")
    lines.append(
        f"`{i['id']}` · Sprint {i['sprint']} · {i['priority']} · Dimensione {SIZE_DESC[i['size']]} · Step: {i['step']}"
    )
    return "\n".join(lines)


def next_monday(today: dt.date) -> dt.date:
    return today + dt.timedelta(days=(7 - today.weekday()) % 7 or 7)


def ensure_labels(gh: GH, repo: str, issues: list[dict]):
    print("\n== Etichette")
    wanted: dict[str, tuple[str, str]] = {}
    for p in ("P0", "P1", "P2"):
        wanted[p] = (PRIORITY_COLORS[p], PRIORITY_DESC[p])
    for i in issues:
        wanted.setdefault(f"area: {i['area']}", (AREA_COLOR, "Parte del sistema"))
        wanted.setdefault(f"tipo: {i['type']}", (TYPE_COLOR, "Tipo di lavoro"))
        wanted.setdefault(f"step: {i['step']}", (STEP_COLOR, "Step del flusso utente o blocco tecnico"))
    wanted[GOOD_FIRST[0]] = (GOOD_FIRST[1], GOOD_FIRST[2])
    wanted.setdefault("bug", ("d73a4a", "Qualcosa non funziona"))
    for name, (color, desc) in wanted.items():
        gh.run(["label", "create", name, "--repo", repo, "--color", color, "--description", desc, "--force"],
               mutating=True)
    print(f"  {len(wanted)} etichette pronte")


def sprint_mondays(start: dt.date, count: int, skip: set[dt.date]) -> list[dt.date]:
    """Lunedì di inizio di ogni sprint, saltando le settimane di pausa."""
    out, d = [], start
    while len(out) < count:
        if d not in skip:
            out.append(d)
        d += dt.timedelta(days=7)
    return out


def ensure_milestones(gh: GH, repo: str, sprints: list[dict], mondays: list[dt.date]) -> None:
    print("\n== Milestone (una per sprint)")
    existing = gh.run(["api", f"repos/{repo}/milestones?state=all&per_page=100"], mutating=False,
                      parse_json=True) if not gh.dry_run else []
    have = {m["title"] for m in (existing or [])}
    for s in sprints:
        if s["title"] in have:
            print(f"  esiste già: {s['title']}")
            continue
        due = mondays[s["n"] - 1] + dt.timedelta(days=4)  # venerdì della settimana
        gh.run(["api", f"repos/{repo}/milestones", "-X", "POST",
                "-f", f"title={s['title']}",
                "-f", f"description=Obiettivo: {s['goal']}",
                "-f", f"due_on={due.isoformat()}T17:00:00Z"], mutating=True)
        print(f"  creata: {s['title']} (scade venerdì {due.strftime('%d/%m')})")


def ensure_issues(gh: GH, repo: str, data: dict) -> dict[str, str]:
    print("\n== Issue")
    sprint_title = {s["n"]: s["title"] for s in data["sprints"]}
    titles = {i["id"]: i["title"] for i in data["issues"]}
    existing = gh.run(["issue", "list", "--repo", repo, "--state", "all", "--limit", "1000",
                       "--json", "number,title,url"], mutating=False, parse_json=True) if not gh.dry_run else []
    numbers: dict[str, int] = {}
    urls: dict[str, str] = {}
    for e in existing or []:
        iid = e["title"].split(" · ", 1)[0].strip()
        if iid in titles:
            numbers[iid] = e["number"]
            urls[iid] = e["url"]

    created = skipped = 0
    for i in topo_order(data["issues"]):
        if i["id"] in numbers:
            skipped += 1
            continue
        body = issue_body(i, numbers, titles)
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
            f.write(body)
            body_path = f.name
        out = gh.run(["issue", "create", "--repo", repo, "--title", issue_title(i), "--body-file", body_path,
                      "--label", ",".join(issue_labels(i)), "--milestone", sprint_title[i["sprint"]]],
                     mutating=True)
        Path(body_path).unlink(missing_ok=True)
        if out is None:  # dry-run
            n = gh.fake_id()
            url = f"https://github.com/{repo}/issues/{n}"
        else:
            url = out.strip().splitlines()[-1]
            n = int(url.rstrip("/").rsplit("/", 1)[-1])
            # Secondo passaggio: ora che il numero è noto, lo scriviamo nel prompt per Claude Code.
            final = issue_body(i, numbers, titles, self_number=n)
            with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
                f.write(final)
                final_path = f.name
            gh.run(["issue", "edit", str(n), "--repo", repo, "--body-file", final_path], mutating=True)
            Path(final_path).unlink(missing_ok=True)
        numbers[i["id"]] = n
        urls[i["id"]] = url
        created += 1
        print(f"  #{n} {issue_title(i)}")
    print(f"  {created} create, {skipped} già presenti")
    return urls


PROJECT_FIELDS = {
    "Priorità": ["P0", "P1", "P2"],
    "Dimensione": ["S", "M", "L"],
    "Sprint": ["Sprint 1", "Sprint 2", "Sprint 3", "Sprint 4"],
}


def ensure_project(gh: GH, repo: str, title: str, data: dict, urls: dict[str, str]):
    print("\n== GitHub Project")
    owner = repo.split("/")[0]
    steps = list(dict.fromkeys(i["step"] for i in data["issues"]))
    areas = list(dict.fromkeys(i["area"] for i in data["issues"]))
    fields_wanted = {**PROJECT_FIELDS, "Step": steps, "Area": areas}

    if gh.dry_run:
        gh.run(["project", "create", "--owner", owner, "--title", title, "--format", "json"], mutating=True)
        for name, opts in fields_wanted.items():
            gh.run(["project", "field-create", "N", "--owner", owner, "--name", name,
                    "--data-type", "SINGLE_SELECT", "--single-select-options", ",".join(opts)], mutating=True)
        print(f"  [dry-run] aggiungerebbe {len(urls)} issue al Project e imposterebbe i campi")
        return

    projects = gh.run(["project", "list", "--owner", owner, "--format", "json", "--limit", "100"],
                      mutating=False, parse_json=True)
    proj = next((p for p in projects.get("projects", []) if p["title"] == title), None)
    if proj is None:
        proj = gh.run(["project", "create", "--owner", owner, "--title", title, "--format", "json"],
                      mutating=True, parse_json=True)
        print(f"  creato: {proj.get('url', title)}")
    else:
        print(f"  esiste già: {proj.get('url', title)}")
    number, project_id = str(proj["number"]), proj["id"]
    try:
        gh.run(["project", "link", number, "--owner", owner, "--repo", repo], mutating=True)
    except RuntimeError as e:
        print(f"  (collegamento al repo non riuscito, si può fare dalla UI: {e})")

    def field_map() -> dict:
        fl = gh.run(["project", "field-list", number, "--owner", owner, "--format", "json", "--limit", "100"],
                    mutating=False, parse_json=True)
        return {f["name"]: f for f in fl.get("fields", [])}

    fields = field_map()
    for name, opts in fields_wanted.items():
        if name not in fields:
            gh.run(["project", "field-create", number, "--owner", owner, "--name", name,
                    "--data-type", "SINGLE_SELECT", "--single-select-options", ",".join(opts)], mutating=True)
            print(f"  campo creato: {name}")
    fields = field_map()

    by_id = {i["id"]: i for i in data["issues"]}
    for iid, url in urls.items():
        item = gh.run(["project", "item-add", number, "--owner", owner, "--url", url, "--format", "json"],
                      mutating=True, parse_json=True)
        i = by_id[iid]
        values = {"Priorità": i["priority"], "Dimensione": i["size"], "Sprint": f"Sprint {i['sprint']}",
                  "Step": i["step"], "Area": i["area"]}
        for fname, val in values.items():
            f = fields.get(fname)
            opt = next((o for o in (f or {}).get("options", []) if o["name"] == val), None)
            if not f or not opt:
                print(f"  attenzione: opzione '{val}' mancante nel campo {fname}")
                continue
            gh.run(["project", "item-edit", "--id", item["id"], "--project-id", project_id,
                    "--field-id", f["id"], "--single-select-option-id", opt["id"]], mutating=True)
        print(f"  nel Project: {iid}")
    print("\n  Ultimo passo a mano (1 minuto, la CLI non lo permette): nel campo Status del Project")
    print("  aggiungi le colonne 'Pronta' e 'In review', così la board è:")
    print("  Todo → Pronta → In Progress → In review → Done")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", required=True, help="ORG/REPO oppure UTENTE/REPO, il repo deve esistere")
    ap.add_argument("--start", help="Lunedì di inizio dello sprint 1 (AAAA-MM-GG). Predefinito: il prossimo lunedì")
    ap.add_argument("--salta", default="",
                    help="Lunedì delle settimane di pausa da saltare, separati da virgola "
                         "(es. 2026-12-21,2026-12-28)")
    ap.add_argument("--project-title", default="Campione · Prototipo")
    ap.add_argument("--no-project", action="store_true", help="Crea solo etichette, milestone e issue")
    ap.add_argument("--dry-run", action="store_true", help="Mostra cosa farebbe senza toccare GitHub")
    args = ap.parse_args()

    if shutil.which("gh") is None:
        sys.exit("Serve la GitHub CLI: https://cli.github.com")
    if "/" not in args.repo:
        sys.exit("--repo deve essere nella forma ORG/REPO")
    start = dt.date.fromisoformat(args.start) if args.start else next_monday(dt.date.today())
    if start.weekday() != 0:
        sys.exit(f"--start deve essere un lunedì, {start} non lo è")

    skip = {dt.date.fromisoformat(x.strip()) for x in args.salta.split(",") if x.strip()}
    for d in skip:
        if d.weekday() != 0:
            sys.exit(f"--salta accetta solo lunedì, {d} non lo è")

    data = load_backlog()
    mondays = sprint_mondays(start, len(data["sprints"]), skip)
    gh = GH(args.dry_run)
    if not args.dry_run:
        gh.run(["auth", "status"], mutating=False)
        gh.run(["repo", "view", args.repo, "--json", "name"], mutating=False)

    print(f"Repo: {args.repo} · {len(data['issues'])} issue nel backlog")
    for n, m in enumerate(mondays, 1):
        print(f"  Sprint {n}: {m.strftime('%d/%m')} – {(m + dt.timedelta(days=4)).strftime('%d/%m/%Y')}")
    ensure_labels(gh, args.repo, data["issues"])
    ensure_milestones(gh, args.repo, data["sprints"], mondays)
    urls = ensure_issues(gh, args.repo, data)
    if not args.no_project:
        ensure_project(gh, args.repo, args.project_title, data, urls)
    print("\nFatto.")


if __name__ == "__main__":
    try:
        main()
    except RuntimeError as e:
        sys.exit(str(e))
