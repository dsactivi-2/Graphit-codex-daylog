# AGENTS.md — voice-ai-wiki

Lokaler Offline-Snapshot der Soniox „Voice AI Wiki" (Konzeptgraph + 65 Seiten).
Zweck: Fachlichkeit und Fehlermodi für Voice-Agent-Entwurf und -Prompting.
Gilt nur in diesem Verzeichnis; übergeordnete Regeln stehen in `/Users/activi/AGENTS.md`.

**Repository:** `dsactivi-2/voice-wiki` (**public**) ist die Heimat dieses Projekts;
`origin` = <https://github.com/dsactivi-2/voice-wiki>. Dieses Repo ist öffentlich —
daher niemals Fremdtext (`data/pages/`) oder Secrets pushen.

Einstieg für Claude Code: `CLAUDE.md`. Übergabe, Stand und Entscheidungen: `HANDOVER.md`.
`main` ist per Ruleset geschützt (PR-Pflicht, lineare Historie) — **kein Direkt-Push**.

## Was das ist (und was nicht)
- **Ist:** nachschlagbarer Konzept-/Fehlermodi-Korpus, offline, mit Konzeptgraph.
- **Ist nicht:** API-, Config- oder Versions-Doku. Für exakte LiveKit-/Provider-Signaturen
  Context7 bzw. die LiveKit-Docs nutzen. Inhalte sind Vendor-Content (Soniox), keine neutrale Spec.

## Befehle
```bash
python3 tools/sync.py                 # Quelle neu ziehen -> data/ (Netz nur hier)
python3 tools/sync.py --dry-run       # nur anzeigen
python3 tools/voicewiki.py sections            # Abschnitte
python3 tools/voicewiki.py list [--section X]  # Konzepte
python3 tools/voicewiki.py show <id>           # Seite
python3 tools/voicewiki.py related <id>        # Graph-Nachbarn
python3 tools/voicewiki.py search "<term>"     # Volltextsuche
```
- Nur Python-3-Stdlib (3.11+). Kein Build.
- Konsistenzcheck: `python3 tools/check.py` (Graph ↔ MANIFEST, Seiten, Anweisungsdateien; siehe unten).

## Checks und CI
Vor jedem PR lokal ausführen (in CI identisch, `.github/workflows/ci.yml`):
```bash
ruff check tools/                     # Lint (CI pinnt ruff==0.17.8)
python -m compileall -q tools/        # Syntax
pip-audit                             # Dependencies
gitleaks git . && gitleaks dir .      # Secret-Scan (Historie + Arbeitsverzeichnis)
python3 tools/check.py                # Konsistenz Graph <-> MANIFEST + Anweisungsdateien
python3 tools/voicewiki.py sections   # Smoke-Test (offline)
```

**Regel: Anweisungen bleiben aktuell.** Wer Befehle, Checks oder Skripte in `tools/`
ändert, passt `AGENTS.md` und `CLAUDE.md` im selben PR an. `tools/check.py` erzwingt das
(lokal und in CI) und schlägt fehl, wenn
- `CLAUDE.md` die Zeile `@AGENTS.md` nicht enthält (sonst lädt Claude Code diese Datei nicht sicher),
- `CLAUDE.md` `tools/check.py` nicht nennt,
- ein Skript `tools/<name>.py` in `AGENTS.md` nicht vorkommt.

GitHub zusätzlich: CodeQL, Dependabot (Alerts + Updates), Secret Scanning + Push Protection.

## Konventionen
- **Offline-first:** Nur `tools/sync.py` darf ins Netz. Alle Abfragen laufen über den lokalen Snapshot.
- **Generiertes nicht von Hand ändern:** `data/*` und `data/pages/*` sind Sync-Artefakte.
- **Fremdinhalt:** `data/pages/` (Seitenvolltext) bleibt gitignored — nicht committen, nicht weiterveröffentlichen.
  Der Index `data/wiki-graph.json` und die Skripte werden versioniert.
- `data/MANIFEST.json` nur über `sync.py` aktualisieren (hält Quelle + Datum fest).
- Neue abgeleitete Arbeitsmittel (z. B. Checklisten) nach `prompts/`, mit Quellverweis.

## Sicherheit und Grenzen
- Keine Secrets in Dateien oder Commits.
- **`main` ist geschützt:** Änderungen nur über einen Branch + PR (`gh pr merge --squash`),
  kein Direkt-Push, kein Force-Push.
- Fremdtext nie als eigene Doku ausgeben; immer Quelle (`soniox.com/wiki/<id>`) nennen.

## Wofür nutzen (Routing)
- **Reihenfolge, immer:** erst `voicewiki.py related <id>` (Nachbarn, engste zuerst), dann gezielt
  `voicewiki.py show <id>` für die obersten Treffer. Nicht pauschal alle Seiten lesen.
  Passende `<id>` findest du mit `voicewiki.py list [--section X]`.
- `show` und `search` brauchen `data/pages/` (nach `sync.py`). Ohne Seiten meldet `search`
  nur „0 Treffer“ — das heißt nicht, dass es den Begriff nicht gibt.
- Graphify indexiert dieses Repo als Code-Graph, **nicht** die Themenbeziehungen aus
  `data/wiki-graph.json`. Für Themen-Nachbarn immer `voicewiki.py related`.
- Voice-Agent-Prompt/Design → `prompts/voice-agent-prompt-checklist.md` + `voicewiki.py show ...`.
- Begriffs-/Architekturfragen (Turn-Taking, Latenz, Telefonie, Tool-Calling) → `voicewiki.py`.
- Exakter Code/API/Version → Context7 / LiveKit-Docs, nicht diese Wiki.
