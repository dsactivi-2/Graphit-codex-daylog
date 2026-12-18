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

## Nächste Schritte

1. LLM fürs Herauslesen wählen (Cloud mit Structured Outputs oder Ollama).
2. Pilot mit einer Woche Codex-6-Stunden-Dateien.
3. Eigenen MCP-Server und Agent-Skill bauen.

Details: Abschnitt „Offene Entscheidungen und nächste Schritte“ im Dokument.

## Hinweis

Keine Rohdaten im Repo: Skysight-Zusammenfassungen und Soniox-Seitentexte bleiben lokal.
