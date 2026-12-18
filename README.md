# Graphit-codex-daylog

Konzept für einen zeitlichen Wissensgraph aus drei Quellen: Codex-Skysight-Zusammenfassungen (Tageslog), Doku der eigenen Repos und Soniox-Konzeptgraph (`dsactivi-2/voice-wiki`). Engine: Graphiti, Datenbank: FalkorDB, Zugriff für Agents über einen eigenen MCP-Server hinter Cloudflare Access (lesen und eintragen, kein Löschen).

Stand: 2026-12-18. Konzeptphase, noch kein Code.

## Inhalt

| Datei | Inhalt |
| --- | --- |
| `docs/Codex-Memory-Graph - Use Case Empfehlung Umsetzung.pdf` | vollständiges Dokument mit Architekturzeichnung |
| `docs/Codex-Memory-Graph - Use Case Empfehlung Umsetzung.docx` | dasselbe als Word-Datei |
| `docs/Codex-Memory-Graph - Use Case Empfehlung Umsetzung.md` | dasselbe als Markdown (Zeichnung nur als Platzhalter) |
| `docs/Graphiti - Installieren Einrichten Skills.md` / `.docx` | Auszug: Stufenplan, Einbau, Organisation, Import, Agent-Zugriff und Skills, Hygiene |
| `docs/Erfahrungsgedaechtnis fuer Agents - Bewertung Abgleich Wahrheit.pdf` / `.docx` / `.md` | Konzept: Agents lernen aus gemessenen Ergebnissen (Bau, Telefonie, Verkauf, Support); Datenmodell, Bewertung, Entscheidungsmodell des Kurators, Skill |

## Nächste Schritte

1. LLM fürs Herauslesen wählen (Cloud mit Structured Outputs oder Ollama).
2. Pilot mit einer Woche Codex-6-Stunden-Dateien.
3. Eigenen MCP-Server und Agent-Skill bauen.

Details: Abschnitt „Offene Entscheidungen und nächste Schritte“ im Dokument.

## Hinweis

Soniox-Seitentexte bleiben lokal. Von den Skysight-Zusammenfassungen liegt nur eine Beispieldatei in `examples/`.

## Weitere Dateien

| Pfad | Inhalt |
| --- | --- |
| `examples/2026-12-16T00-00-00-YOuY-6h-memory-summary.md` | Beispiel einer Codex-Skysight-6-Stunden-Zusammenfassung (Importformat) |
| `voice-wiki-pr10/` | `AGENTS.md`, `CLAUDE.md`, `tools/check.py` aus dem Branch `docs/agent-instructions-graph` von `dsactivi-2/voice-wiki` (PR #10, geschlossen, nicht gemergt). Kopie zur Referenz; die eigentliche Heimat ist das voice-wiki-Repo. |
