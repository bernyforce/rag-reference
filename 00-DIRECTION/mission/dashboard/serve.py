#!/usr/bin/env python3
"""Dashboard operateur POST-V1 — HTML + HTMX, branche sur la source de verite.

Ne contient AUCUNE donnee de mission en dur : tout vient de state.json.
HTMX interroge /fragment toutes les 2 s. htmx.min.js est servi LOCALEMENT
(aucun CDN obligatoire, aucun cloud). Ecoute uniquement sur 127.0.0.1.

Le fragment porte une marque `source-verite:<sha16 de state.json>` : c'est ce qui
prouve au controleur que la page reflete l'etat persistant et non une checklist
HTML remplie a la main. Si l'etat change, la marque change.
"""
import hashlib
import html
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
ETAT = BASE / "state.json"
CHECKLIST = BASE / "FINAL-CHECKLIST.json"
CONTRAT = BASE / "FINAL-CONTRACT.json"
HTMX = Path(__file__).resolve().parent / "htmx.min.js"
# Racine du bus (S0-R cycle 5) : surchargeable par NEXUS_BUS_ROOT pour les tests isoles.
BUS_ROOT = Path(os.environ.get("NEXUS_BUS_ROOT") or BASE.parent / "bus").resolve()
PORT = int(os.environ.get("NEXUS_PORT") or 8771)  # NEXUS_PORT : tests isoles seulement
URL = f"http://127.0.0.1:{PORT}/"

COULEUR = {
    "PASS": "#1a7f37", "V2_VERIFIED": "#1a7f37", "V1_CHECKED": "#2da44e",
    "V0_TESTED": "#9a6700", "EVIDENCE_READY": "#9a6700",
    "TODO": "#6e7781", "READY": "#0969da", "EXECUTING": "#0969da",
    "FAIL": "#cf222e", "FAIL_CORRECTABLE": "#cf222e", "RETRY_EXHAUSTED": "#cf222e",
    "BLOCKED": "#bf3989", "DEFERRED": "#8250df",
    "HUMAN_DECISION_REQUIRED": "#bf3989", "PLAN_INVALID": "#cf222e",
    "STOP-THE-LINE": "#cf222e", "EVIDENCE_MISSING": "#9a6700",
}


def projeter_bus() -> dict:
    """Projection du bus recalculee a chaque requete depuis tasks/*.json et events.jsonl."""
    comptes, attente = {}, 0
    for f in sorted((BUS_ROOT / "tasks").glob("*.json")):
        t = json.loads(f.read_text(encoding="utf-8"))
        comptes[t.get("status", "?")] = comptes.get(t.get("status", "?"), 0) + 1
        attente += bool(t.get("status") == "PENDING" and t.get("depends_on"))
    ev = BUS_ROOT / "events.jsonl"
    src = hashlib.sha256(ev.read_bytes()).hexdigest() if ev.is_file() else None
    proj = {"schema": 1, "task_counts": dict(sorted(comptes.items())),
            "tasks_total": sum(comptes.values()), "pending_with_dependencies": attente,
            "source_sha256": src}
    proj["state_sha256"] = hashlib.sha256(json.dumps(proj, sort_keys=True).encode()).hexdigest()
    return proj


def charge_etat():
    return json.loads(ETAT.read_text(encoding="utf-8"))


def sha_etat():
    return hashlib.sha256(ETAT.read_bytes()).hexdigest() if ETAT.is_file() else ""


def pastille(statut):
    c = COULEUR.get(str(statut).upper(), "#6e7781")
    return f'<span class="pill" style="background:{c}">{html.escape(str(statut))}</span>'


def esc(v, defaut="—"):
    if v in (None, "", [], {}):
        return defaut
    return html.escape(str(v))


def millisecondes_depuis(ts):
    if not ts:
        return "—"
    from datetime import datetime, timezone
    try:
        t = datetime.fromisoformat(str(ts).replace("Z", "+00:00"))
        d = (datetime.now(timezone.utc) - t).total_seconds()
        if d < 60:
            return f"{int(d)} s"
        if d < 3600:
            return f"{int(d // 60)} min"
        return f"{d / 3600:.1f} h"
    except Exception:
        return "—"


def fragment():
    """Rendu complet depuis state.json. Aucune donnee inventee."""
    e = charge_etat()
    sha16 = sha_etat()[:16]
    taches = e.get("taches", {})
    out = []

    # Marque de liaison : le controleur exige de la retrouver dans la page.
    out.append(f'<span id="marque" hidden>source-verite:{sha16}</span>')

    # ---- En-tete
    out.append('<div class="head">')
    out.append(f'<h1>{esc(e.get("mission_id"))} — Socle Déterministe POST-V1</h1>')
    v = e.get("verdict_global") or {}
    out.append('<div class="badges">')
    out.append(pastille(v.get("statut", "FAIL")))
    out.append(f'<span class="pill" style="background:#57606a">Version contrat {esc(e.get("version_contrat"))}</span>')
    out.append('<span class="pill" style="background:#cf222e">Auto-validation : INTERDITE</span>')
    out.append(f'<span class="pill" style="background:{COULEUR["EXECUTING"]}">État global : {esc(e.get("etat_global"))}</span>')
    out.append("</div>")

    # ---- Progression V2 reelle, calculee depuis l'etat
    v2 = [t for t in taches.values() if t.get("CURRENT_STATE") == "V2_VERIFIED"]
    total = len(taches)
    pct = int(round(100.0 * len(v2) / total)) if total else 0
    out.append('<div class="barwrap"><div class="bar"><div class="fill" style="width:%d%%"></div></div>'
               '<div class="barlabel">Progression V2 réelle : %d %% — %d critère(s) V2_VÉRIFIÉ sur %d</div></div>'
               % (pct, pct, len(v2), total))
    out.append("</div>")

    # ---- But final
    o = e.get("objectif") or {}
    out.append('<section><h2>But final</h2>')
    out.append(f'<p>{esc(o.get("enonce"))}</p>')
    out.append(f'<p class="muted">Condition de fin : {esc(o.get("condition_de_fin"))}</p>')
    out.append("</section>")

    # ---- Plan et checklist geles
    out.append('<section><h2>Plan &amp; checklist gelés</h2>')
    out.append('<table><tbody>')
    out.append(f'<tr><td>SHA-256 du contrat</td><td class="mono">{esc(e.get("sha_contrat"))}</td></tr>')
    out.append(f'<tr><td>SHA-256 de la checklist gelée</td><td class="mono">{esc(e.get("sha_checklist_gele"))}</td></tr>')
    out.append(f'<tr><td>Dernière mise à jour de l\'état</td><td class="mono">{esc(e.get("maj_le"))}</td></tr>')
    out.append(f'<tr><td>Empreinte de l\'état (liaison)</td><td class="mono">source-verite:{sha16}</td></tr>')
    out.append("</tbody></table></section>")

    # ---- Tache courante avec les 7 champs obligatoires (section 6)
    out.append('<section><h2>Tâche courante — 8 champs obligatoires</h2>')
    tc = e.get("tache_courante")
    non_terminales = {"READY", "EXECUTING", "FAIL_CORRECTABLE", "BLOCKED"}
    etats_fin = {"V2_VERIFIED", "RETRY_EXHAUSTED", "DEFERRED", "HUMAN_DECISION_REQUIRED"}
    courante = taches.get(tc) if tc else None
    if courante is None:
        # On privilegie une tache reellement en cours ; sinon la prochaine a
        # faire. Les huit champs restent affiches dans TOUS les cas : une tache
        # non terminale sans NEXT_ACTION visible serait une attente silencieuse.
        cours = [t for t in taches.values() if t.get("CURRENT_STATE") in non_terminales]
        if not cours:
            cours = [t for t in taches.values() if t.get("CURRENT_STATE") not in etats_fin]
        if not cours:
            cours = list(taches.values())
        courante = cours[0] if cours else None
    if courante:
        out.append('<table><tbody>')
        for champ in ["TASK_ID", "CURRENT_STATE", "CURRENT_ACTION", "OWNER",
                      "START_TIME", "HEARTBEAT", "NEXT_ACTION", "TIMEOUT"]:
            val = courante.get(champ)
            aff = pastille(val) if champ == "CURRENT_STATE" else esc(val)
            libelle = {"OWNER": "Agent responsable", "NEXT_ACTION": "Prochaine action"}.get(champ, champ)
            out.append(f'<tr><td><strong>{libelle}</strong></td><td>{aff}</td></tr>')
        out.append(f'<tr><td><strong>Durée dans l\'état</strong></td><td>{millisecondes_depuis(courante.get("HEARTBEAT"))}</td></tr>')
        out.append("</tbody></table>")
    else:
        out.append('<p class="muted">Aucune tâche suivie.</p>')
    out.append("</section>")

    # ---- Pipeline
    out.append('<section><h2>Pipeline</h2><div class="pipe">')
    etapes = ["PLAN", "READY", "EXECUTING", "EVIDENCE_READY", "V0", "V1", "V2", "VERIFIED"]
    for i, et in enumerate(etapes):
        out.append(f'<span class="step">{et}</span>')
        if i < len(etapes) - 1:
            out.append('<span class="arrow">→</span>')
    out.append("</div></section>")

    # ---- Checklist complete
    out.append('<section><h2>Checklist gelée — une case ne se coche qu\'en V2_VERIFIED</h2>')
    out.append('<table><thead><tr><th></th><th>ID</th><th>Critère</th><th>État</th>'
               '<th>Niveau</th><th>Retries</th><th>Vérifié par</th><th>Preuve</th></tr></thead><tbody>')
    for tid, t in taches.items():
        coche = "☑" if t.get("CURRENT_STATE") == "V2_VERIFIED" else "☐"
        cls = " class=\"done\"" if t.get("CURRENT_STATE") == "V2_VERIFIED" else ""
        ret = f'{t.get("tentatives", 0)}/{t.get("max_retries", 0)}'
        preuve = t.get("preuve") or "—"
        out.append(f'<tr{cls}><td>{coche}</td><td class="num">{esc(tid)}</td>'
                   f'<td>{esc(t.get("libelle", tid))}</td>'
                   f'<td>{pastille(t.get("CURRENT_STATE"))}</td>'
                   f'<td>{esc(t.get("niveau_preuve"), "AUCUN")}</td>'
                   f'<td class="num">{ret}</td>'
                   f'<td>{esc(t.get("verifie_par"))}</td>'
                   f'<td class="mono small">{esc(preuve)}</td></tr>')
    out.append("</tbody></table></section>")

    # ---- Preuves
    out.append('<section><h2>Preuves</h2>')
    preuves = e.get("preuves") or []
    if not preuves:
        out.append('<p class="muted">Aucune preuve enregistrée (EVIDENCE_MISSING, jamais inventée).</p>')
    else:
        out.append('<table><thead><tr><th>Tâche</th><th>Chemin</th><th>Taille</th>'
                   '<th>SHA-256</th><th>Niveau</th></tr></thead><tbody>')
        for p in preuves:
            chemin = Path(p.get("chemin", ""))
            taille = f"{chemin.stat().st_size} o" if chemin.is_file() else "absent"
            out.append(f'<tr><td>{esc(p.get("tache"))}</td>'
                       f'<td class="mono small">{esc(p.get("chemin"))}</td>'
                       f'<td class="num">{taille}</td>'
                       f'<td class="mono small">{esc(p.get("sha256"))}</td>'
                       f'<td>{esc(p.get("niveau"))}</td></tr>')
        out.append("</tbody></table>")
    out.append("</section>")

    # ---- Blocages, decisions humaines, retries
    out.append('<section><h2>Blocages / décisions humaines / retries</h2><div class="grid">')
    out.append('<div class="card blk"><h3>Blocages</h3>')
    bl = e.get("blocages") or []
    out.append('<ul class="tight">' + ("".join(f"<li>{esc(b)}</li>" for b in bl) if bl else "<li>Aucun</li>") + "</ul></div>")
    out.append('<div class="card ko"><h3>Décisions humaines (HUMAN_DECISION_REQUIRED)</h3>')
    dh = e.get("decisions_humaines") or []
    if dh:
        out.append('<ul class="tight">')
        for d in dh:
            out.append(f'<li><strong>{esc(d.get("id"))}</strong> — {esc(d.get("question"))}</li>')
        out.append("</ul>")
    else:
        out.append('<p class="muted">Aucune.</p>')
    out.append("</div>")
    out.append('<div class="card ok"><h3>Retries (persistants)</h3>')
    rt = {k: t for k, t in taches.items() if t.get("tentatives")}
    out.append('<ul class="tight">' + ("".join(f"<li>{esc(k)} : {v['tentatives']}/{v.get('max_retries')}</li>" for k, v in rt.items()) if rt else "<li>Aucun retry consommé</li>") + "</ul></div>")
    out.append("</div></section>")

    # ---- Services et ressources
    out.append('<section><h2>Services &amp; ressources</h2><table><tbody>')
    for k, lib in [("proxy", "Proxy LiteLLM (4000)"), ("ollama", "Ollama"), ("modele_resident", "Modèle résident"),
                   ("ram", "RAM"), ("bus", "Bus agent-ledger"), ("persistance", "Persistance"),
                   ("dernier_checkpoint", "Dernier checkpoint")]:
        out.append(f'<tr><td>{lib}</td><td class="mono small">{esc((e.get("services") or {}).get(k), "non mesuré")}</td></tr>')
    out.append("</tbody></table></section>")

    # ---- Dernier PASS reel (source : verdict_global de state.json), sinon aucun PASS
    out.append('<section><h2>Dernier PASS</h2>')
    if v.get("statut") == "PASS":
        out.append(f'<p>{pastille("PASS")} {esc(v.get("motif"))}</p>')
        out.append(f'<p class="muted">Vérifié le : {esc(e.get("verifie_le"))}</p>')
    else:
        out.append(f'<p>Aucun PASS. Dernier verdict : {pastille(v.get("statut", "FAIL"))} {esc(v.get("motif"))}</p>')
    out.append("</section>")

    out.append(f'<div class="foot muted">Source de vérité : {esc(str(ETAT))} · '
               f'page d\'accès : {URL} · liaison vérifiée par le contrôleur</div>')
    return "\n".join(out)


PAGE = """<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>POST-V1 — Dashboard Socle Déterministe</title>
<script src="/htmx.min.js"></script>
<style>
:root { color-scheme: light; }
* { box-sizing: border-box; }
body { margin:0; padding:22px; font:15px/1.55 -apple-system,BlinkMacSystemFont,"SF Pro Text",system-ui,sans-serif;
       background:#f6f8fa; color:#1f2328; max-width:1180px; margin:0 auto; }
h1 { font-size:20px; margin:0 0 6px; }
h2 { font-size:13px; text-transform:uppercase; letter-spacing:.07em; color:#57606a;
     margin:0 0 12px; border-bottom:1px solid #d0d7de; padding-bottom:6px; }
h3 { font-size:13.5px; margin:0 0 8px; }
section { background:#fff; border:1px solid #d0d7de; border-radius:8px; padding:15px 17px; margin-bottom:14px; }
.head { margin-bottom:14px; }
.badges { display:flex; gap:7px; flex-wrap:wrap; margin-top:8px; }
.pill { display:inline-block; padding:3px 10px; border-radius:999px; color:#fff;
        font-size:11px; font-weight:600; white-space:nowrap; }
table { width:100%; border-collapse:collapse; font-size:13px; }
th { text-align:left; color:#57606a; font-size:10.5px; text-transform:uppercase;
     letter-spacing:.05em; padding:6px 8px; border-bottom:1px solid #d0d7de; }
td { padding:7px 8px; border-bottom:1px solid #eaeef2; vertical-align:top; }
tr.done { background:#f0fff4; }
.muted { color:#57606a; font-size:12.5px; }
.mono { font-family:ui-monospace,SFMono-Regular,Menlo,monospace; }
.small { font-size:11.5px; }
.num { font-variant-numeric:tabular-nums; color:#57606a; }
ul.tight { margin:5px 0; padding-left:19px; }
ul.tight li { margin:3px 0; font-size:13px; }
.barwrap { margin-top:14px; }
.bar { height:8px; background:#eaeef2; border-radius:4px; overflow:hidden; }
.fill { height:100%; background:#1f883d; transition:width .4s ease; }
.barlabel { font-size:12px; color:#57606a; margin-top:5px; }
.grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr)); gap:11px; }
.card { border:1px solid #d0d7de; border-radius:6px; padding:11px 13px; }
.card.ok { border-left:3px solid #1a7f37; }
.card.ko { border-left:3px solid #cf222e; background:#fff5f5; }
.card.blk { border-left:3px solid #bf3989; }
.pipe { display:flex; flex-wrap:wrap; align-items:center; gap:4px; font-size:11.5px; }
.step { background:#eaeef2; border-radius:4px; padding:3px 8px; font-weight:600; }
.arrow { color:#8c959f; }
.foot { text-align:center; padding:6px; font-size:11.5px; }
.chrome { padding:8px 12px; font-size:12.5px; background:#f6f8fa; border-bottom:1px solid #d0d7de; }
.chrome a { color:#0969da; }
</style></head>
<body>
<!-- Lien d'acces PERSISTANT (hors zone HTMX : hx-swap ne l'efface pas).
     C'est le lien que le controleur verifie comme reellement testable. -->
<header class="chrome">
  <strong>Dashboard opérateur — Socle Déterministe POST-V1</strong>
  &nbsp;·&nbsp; lien d'accès testé :
  <a id="lien-acces" href="http://127.0.0.1:8771/">http://127.0.0.1:8771/</a>
  &nbsp;·&nbsp; endpoint fragment :
  <a id="lien-endpoint" href="http://127.0.0.1:8771/fragment">http://127.0.0.1:8771/fragment</a>
</header>
<div hx-get="/fragment" hx-trigger="load, every 2s" hx-swap="innerHTML">
  <p class="muted">Chargement de l'état…</p>
</div>
<!-- S0-R cycle 6 : bus visible sur la page principale, rafraîchi depuis /bus-fragment. -->
<section id="bus-agent-ledger" aria-label="Bus agent-ledger">
  <div hx-get="/bus-fragment" hx-trigger="load, every 2s" hx-swap="innerHTML">
    <p class="muted">Chargement du bus agent-ledger…</p>
  </div>
</section>
</body></html>
"""


class Handler(BaseHTTPRequestHandler):
    def _envoie(self, corps, ctype):
        data = corps.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        chemin = self.path.split("?")[0]
        try:
            if chemin == "/":
                self._envoie(PAGE, "text/html; charset=utf-8")
            elif chemin == "/fragment":
                self._envoie(fragment(), "text/html; charset=utf-8")
            elif chemin == "/state.json":
                self._envoie(json.dumps(charge_etat(), ensure_ascii=False, indent=2),
                             "application/json; charset=utf-8")
            elif chemin == "/bus-state.json":
                self._envoie(json.dumps(projeter_bus(), ensure_ascii=False, indent=2),
                             "application/json; charset=utf-8")
            elif chemin == "/bus-fragment":
                p = projeter_bus()
                marque = (p["source_sha256"] or "")[:16]
                lignes = "".join(f"<li>{html.escape(k)} : {v}</li>" for k, v in p["task_counts"].items())
                sha = p["source_sha256"] or "absent"
                self._envoie(f'<div data-bus-source="{marque}"><p><strong>Bus agent-ledger</strong> : '
                             f'{p["tasks_total"]} tâches · bus-source:{marque}</p><ul>{lignes}</ul>'
                             f'<p>SHA-256 source (events.jsonl) : <code>{sha}</code> · '
                             f'<a href="/bus-state.json">/bus-state.json</a></p></div>',
                             "text/html; charset=utf-8")
            elif chemin == "/htmx.min.js":
                data = HTMX.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "application/javascript; charset=utf-8")
                self.send_header("Content-Length", str(len(data)))
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                self.wfile.write(data)
            else:
                self.send_error(404)
        except Exception as exc:
            self.send_error(500, str(exc))

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Dashboard POST-V1 sur {URL}", flush=True)
    srv.serve_forever()
