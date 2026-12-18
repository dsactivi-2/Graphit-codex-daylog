# CLAUDE.md

Einstieg für Claude Code. **Die vollständigen Projektanweisungen stehen in `AGENTS.md`** —
dieses File hält nur den Kern, damit beide nicht auseinanderlaufen. Die folgende Zeile
lädt `AGENTS.md` beim Start mit (Import, nicht entfernen; `tools/check.py` prüft sie):

@AGENTS.md

- **Projekt:** `voice-ai-wiki` — Offline-Snapshot der Soniox „Voice AI Wiki"
  (Konzeptgraph + 65 Seiten) für Voice-Agent-Entwurf und -Prompting.
- **Repo (public):** <https://github.com/dsactivi-2/voice-wiki>. `main` ist per
  Ruleset geschützt: **kein Direkt-Push**, nur über PR (squash/rebase).
- **Befehle, Regeln, Grenzen:** siehe `AGENTS.md`. Übergeordnete Home-Regeln:
  `/Users/activi/AGENTS.md`.
- **Frischer Clone:** zuerst `python3 tools/sync.py` (die Seiten sind gitignored).
- **Konzeptgraph nutzen:** erst `python3 tools/voicewiki.py related <id>`, dann gezielt
  `show <id>` (Details unter „Routing“ in `AGENTS.md`).
- **Checks vor dem PR:** `ruff check tools/`, `python -m compileall -q tools/`, `pip-audit`,
  `gitleaks git .`, `python3 tools/check.py`.
- **Regel:** Wer Befehle, Checks oder `tools/` ändert, aktualisiert `AGENTS.md` und
  `CLAUDE.md` im selben PR (wird von `tools/check.py` erzwungen).
