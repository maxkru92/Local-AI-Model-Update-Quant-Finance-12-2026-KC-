# Krupp Capital — Local AI Setup · 12/2026

**Quant Trading · Quant Coding · Quant Analyse — lokal auf Apple Silicon.**
Stand: **21.12.2026** · Hardware: **Apple M3 Max (30 GPU-Kerne), 36 GB RAM** ·
Runtimes: **Kapitsa** (Speed Lane) + **oMLX** (Breadth Lane)

[English version](README.en.md) · [Benchmark-Details](benchmarks/2026-12-21/README.md) ·
[Archiv früherer Stände](archive/README.md) · [Changelog](CHANGELOG.md)

![KC Local AI Stack Übersicht — Benchmark 21.12.2026](assets/kc-local-ai-overview-2026-12.svg)

## Das Bild in 30 Sekunden

- **Qwen3.6-35B-A3B ist der Daily Driver.** Kapitsa Agent-Ready **96**, als
  einziges Modell **9/9 Tool Calls**, 189.9 tok/s Generation (DFlash2).
  In oMLX 91.1 tok/s (1k) bzw. 84.6 tok/s (4k) und MMLU **88/100**.
- **Qwen4-35B-A3B ist der Long-Context-Kandidat.** Agent-Ready 87 (7/9),
  in oMLX 81.7 tok/s bei 1k, fällt bei 4k aber auf 46.9 tok/s.
- **Nemotron-3.5 Lightning führt aus.** Agent-Ready 86 (7/9), 135.6 tok/s —
  die Execution Layer für lange Tool-Loops, nicht das tiefe Reasoning-Gehirn.
- **Nemotron Dory 1.0 (4B) wacht.** Agent-Ready 72 (5/9), nur 3.3 GB Peak —
  Sentinel/Router, immer an, billig, klein.
- **Muse Glimmer 1.5 30B widerspricht.** Nur 16.1 tok/s in oMLX, aber dicht,
  multimodal und als Deep Second Opinion für Modellkritik gesetzt.
- **Gemma-4-31B bleibt** Researcher/Erklärer im Roster. Kein eigener Lauf im
  Paket vom 21.12.2026, aber exakte externe Werte zum selben Modell
  (`divinetribe/gemma-4-31b-it-abliterated-4bit-mlx`): **~15 tok/s auf M4 Max**
  (HF-Model-Card, mlx-lm 0.21+) und **Agent-12: 11/12 easy, 8/8 hard,
  26 tok/s auf M5 Max** (Maintainer-Messung).

> **Governance, nicht verhandelbar:** Kein lokales Modell hat Signal- oder
> Execution-Autorität. Quant Trading ist für jedes Modell bewusst auf
> **Support** gedeckelt — Briefing, Pre-Mortem, Journal, Struktur-Kritik.
> Deterministische Pricer, Risk-Engine und Trader entscheiden.

## Aktueller Stack

![Aktueller Stack — Modelle, Runtime, Rolle und Benchmark 21.12.2026](assets/kc-local-ai-stack-2026-12.svg)

<details><summary>Tabelle als Text</summary>

| Modell | Runtime | Rolle bei KC | Benchmark 21.12.2026 |
|---|---|---|---|
| `qwen3.6-35b-a3b-4bit` | Kapitsa + oMLX | Daily Driver: Coding, Analyse, Agentik | Agent-Ready 96 · 9/9 Tools · 189.9 tok/s (Kapitsa) |
| `nace-ai--Qwen4-35B-A3B-MLX-4bit` | Kapitsa + oMLX | Long-Context-Flaggschiff-Kandidat | Agent-Ready 87 · 7/9 Tools · 91.5 tok/s (Kapitsa, MTP) |
| `nemotron-3.5-lightning-nvfp4` | Kapitsa | Agent Execution Layer | Agent-Ready 86 · 7/9 Tools · 135.6 tok/s |
| `nemotron-labs-dory1.0-4b-nvfp4` | Kapitsa | Sentinel / Router | Agent-Ready 72 · 5/9 Tools · 63.4 tok/s (Median) · 3.3 GB |
| `Muse-Glimmer-1.5-30B-Uncensored-oQ4e` | oMLX | Deep Second Opinion | 16.1 tok/s TG (1k) · 15.6 tok/s (4k) · 16.2 GB Peak |
| `gemma-4-31b-it-abliterated-4bit-mlx` | oMLX | Researcher / Erklärer | extern: ~15 tok/s (M4 Max, HF-Card) · Agent-12 11/12 + 8/8, 26 tok/s (M5 Max) |

</details>

Zwei Lanes, ein Grund: **Kapitsa** ist auf Qwen + Nemotron spezialisiert und
liefert den Durchsatz für Agenten-Arbeit. **oMLX** trägt die Breite — dichte
und multimodale Modelle wie Glimmer und Gemma, die Kapitsa nicht führt.

## Stärke-Disziplinen

KC-Routing ist eine qualitative Einschätzung aus Einsatz + Benchmark,
**kein Score und kein Benchmark**. Primär = erste Wahl für diese Disziplin,
Support = zuarbeiten/prüfen, — = nicht dafür einsetzen.

![Stärke-Disziplinen — Quant Trading, Quant Coding, Quant Analyse, Agent/Ops](assets/kc-local-ai-disciplines-2026-12.svg)

<details><summary>Tabelle als Text</summary>

| Modell | Quant Trading | Quant Coding | Quant Analyse | Agent / Ops |
|---|---|---|---|---|
| Qwen3.6-35B-A3B | Support | **Primär** | **Primär** | **Primär** |
| Qwen4-35B-A3B | Support | **Primär** | **Primär** | Support |
| Nemotron-3.5 Lightning | Support | Support | Support | **Primär** |
| Nemotron Dory 1.0 4B | Support (Vorfilter) | Support (Kleinteile) | — | **Primär** (Sentinel) |
| Muse Glimmer 1.5 30B | Support (Sparring) | **Primär** (Review) | **Primär** | Support |
| Gemma-4-31B | Support | Support | **Primär** | — |

</details>

### Was das konkret heißt

**Quant Trading (Support für alle).** Pre-Market-Briefing-Synthese,
Watchlist-/Headline-Triage (Dory als Vorfilter, Nemotron für Checklisten),
Pre-Mortem und Bias-Check vor dem Trade (Glimmer), Post-Trade-Review und
Journal (Qwen3.6), Options-Struktur-Kritik zu Skew, Pin-Risk, Assignment und
Hedge-Kosten (Glimmer). Zahlen werden immer im Pricer verifiziert — ein
Modell, das eine Greeks-Zahl „erinnert“, ist ein Fehler, kein Feature.

**Quant Coding.** Qwen3.6 trägt den Alltag: Backtest-/Pipeline-Code,
Feature-Engineering, Daten-Checks, Tool-Calling im Agenten-Loop (9/9 im Test).
Qwen4 übernimmt, wenn die ganze Codebase oder lange Papers in einen Kontext
müssen. Glimmer macht das kritische Code-Review und die schwierigen Bugs —
langsam, aber dicht. Nemotron führt klar umrissene Schritte aus, Dory
klassifiziert und validiert Schemata.

**Quant Analyse.** Qwen4/Qwen3.6 für lange Dokumente, HMM-/Regime-Lesarten
und Szenario-Bibliotheken; Glimmer als Devil's Advocate gegen die eigene
These (Annahmen-Stress, Modellkritik); Gemma für wissensdichte Recherche,
Erklärungen und Lehrmaterial. Dory ist hier bewusst raus — 4B ist kein Analyst.

## Benchmark 21.12.2026 — die Zahlen

### Kapitsa: Agent-Ready Score

Zusammensetzung laut Kapitsa: Tool Calls 40 · 32K Prompt lesen 20 ·
Writing 20 · Context in Memory 20. Kontext im Test: 66K.

| Modell | Score | Tool Calls | 32K Prompt | Writing | Generation | Prefill | TTFT | Peak | Decoding |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| qwen3.6-35b-a3b-4bit | **96** | 9/9 | 34 s | 204 tok/s | 189.9 tok/s | 1,404 tok/s | 2.9 s | 20.9 GB | DFlash2 |
| nace-ai--Qwen4-35B-A3B-MLX-4bit | 87 | 7/9 | 32 s | 91 tok/s | 91.5 tok/s | 1,098 tok/s | 3.8 s | 21.8 GB | MTP |
| nemotron-3.5-lightning-nvfp4 | 86 | 7/9 | 36 s | 125 tok/s | 135.6 tok/s | 1,215 tok/s | 3.4 s | 18.5 GB | Standard |
| nemotron-labs-dory1.0-4b-nvfp4 | 72 | 5/9 | 1.1 min | 49 tok/s | 63.4 tok/s¹ | 688 tok/s¹ | 6.1 s¹ | 3.3 GB | Standard |

¹ Median aus 3 Läufen (63.6 / 63.4 / 62.3 tok/s). Tool Calling: Pass bei allen Läufen.

### oMLX: Durchsatz & Genauigkeit

Kontext: Code (Python), oMLX v0.8.8, macOS 27.2.1, M3 Max (30c), 36 GB.
PP = Prefill, TG = Generation, jeweils PP 1k/4k → TG 128.

| Modell | PP 1k | TG 1k | TTFT 1k | PP 4k | TG 4k | TTFT 4k | Peak 1k/4k |
|---|---:|---:|---:|---:|---:|---:|---:|
| qwen3.6-35b-a3b-4bit | 1,242.4 | **91.1** | 824 ms | 1,254.1 | **84.6** | 3,266 ms | 19.4 / 20.1 GB |
| nace-ai--Qwen4-35B-A3B-MLX-4bit | 753.8 | 81.7 | 1,359 ms | 814.7 | 46.9 | 5,028 ms | 22.3 / 22.5 GB |
| Muse-Glimmer-1.5-30B-Uncensored-oQ4e | 163.8 | 16.1 | 6,253 ms | 159.2 | 15.6 | 25,726 ms | 16.2 / 16.4 GB |

Alle tok/s. Batch-Skalierung (TG, 1×/2×/4×): Qwen3.6 91.1 / 132.1 / 195.5 ·
Qwen4 81.7 / 67.1 / 94.0 · Glimmer 16.1 / 29.7 / 52.2.
Genauigkeit: Qwen3.6 MMLU **88.0 % (88/100)** in 755.1 s — einziger
Genauigkeits-Lauf im Paket, kein Vergleichswert für die anderen Modelle.

### Ehrliche Grenzen dieser Zahlen

- **Kapitsa- und oMLX-Werte sind nicht 1:1 vergleichbar.** Andere Engine,
  anderes Decoding (DFlash2 / MTP / Standard), anderer Testaufbau.
  Qwen3.6 mit 189.9 tok/s (Kapitsa) vs. 91.1 tok/s (oMLX) ist ein
  Engine-/Decoding-Unterschied, kein Modellwiderspruch.
- Der Agent-Ready Score ist Kapitsas Komposit, kein KC-Score.
- Die oMLX-Exporte nennen Qwen4 in der Beschreibung „8bit“, obwohl der
  Modellname `MLX-4bit` sagt — Metadaten-Widerspruch, hier unverändert
  übernommen und markiert statt geglättet.
- Ein Lauf pro Konfiguration (Dory: drei). Keine Streuung, keine
  Signifikanz — Richtwerte fürs Routing, keine Rangliste für die Ewigkeit.
- Vollständige Tabellen, Quellen-Links und Datei-Hashes:
  [benchmarks/2026-12-21](benchmarks/2026-12-21/README.md) ·
  Rohdaten: [data/benchmarks-2026-12-21.json](data/benchmarks-2026-12-21.json)

## Modellkarten

### Qwen3.6-35B-A3B — Daily Driver
35B gesamt / 3B aktiv, 262k Kontext. Stärkstes belegtes Agenten-Profil im
Roster und im eigenen Test klar vorn. Einsatz: Quant Coding, Pipeline- und
Backtest-Arbeit, Daten-Checks, Journaling, Tool-Loops. Grenze: kürzerer
Kontext als Qwen4/Glimmer; 4-bit-Quantisierung kostet Qualität gegenüber BF16.

### Qwen4-35B-A3B — Long-Context-Kandidat
35B / 3B aktiv, nativ ~1M Kontext, Vision. Einsatz: ganze Repos und lange
Papers in einem Kontext, Dashboard-/Chart-Bilder lesen, Repo-Level-Refactoring.
Grenzen: neu, Terminal-Arbeit schwächer als Qwen3.6, TG-Einbruch bei 4k in
oMLX (81.7 → 46.9 tok/s), großer Footprint trotz A3B. Löst Qwen3.6 als Daily
Driver erst ab, wenn es das im eigenen Eval beweist — nicht per Release-Chart.

### Nemotron-3.5 Lightning — Execution Layer
30B / 3B aktiv, Mamba-2/MoE-Hybrid, NVFP4. Einsatz: langlebige Tool-Loops,
Monitoring, Ingestion-Checks, Alert-Triage, Overnight-Batch-Zusammenfassungen.
Grenze: nicht das tiefe Reasoning-Gehirn; Architektur-Entwurf und Modellkritik
gehen an Qwen/Glimmer.

### Nemotron Dory 1.0 4B — Sentinel / Router
4B dense, looped, ~3.3 GB Peak im Test. Einsatz: Always-on-Vorfilter,
Headlines taggen/routen, Log-Parsing, Schema-Validierung, Ticket-Routing.
Grenzen: English-only, 4B-Halluzinationsrisiko, 5/9 Tool Calls — danach
entscheidet immer ein deterministisches System oder ein größeres Modell.

### Muse Glimmer 1.5 30B — Deep Second Opinion
~30B dense, multimodal, oQ4e Mixed Precision. Einsatz: Modellkritik,
Annahmen-Stress, Gegenposition zur HMM-Regime-Lesart, Code-Review,
Options-Struktur-Sparring. Grenzen: dense = langsames Decode ohne Draft
(16.1 tok/s, TTFT 25.7 s bei 4k); „Uncensored“ ist ein Dritt-Edit — keine
Zusatzfähigkeit, Herkunft prüfen, keine ungeprüften client-facing Outputs.

### Gemma-4-31B — Researcher / Erklärer
31B dense, 128k Kontext, abliterated Dritt-Edit. Einsatz: wissens-/mathe-
dichte Recherche, Konzepte erklären, Doku und Lehrmaterial entwerfen.
Grenzen: langsames dense Decode, schwaches Tool-/Agenten-Profil im
KC-Einsatz — kein Agenten-Loop bei uns, auch wenn Agent-12 extern stark
aussieht. Externe Benchmarks zum exakt diesem Modell
(`divinetribe/gemma-4-31b-it-abliterated-4bit-mlx`, Basis
`null-space/gemma-4-31b-it-abliterated`, 4-bit affine g64, 17.3 GB,
128K Kontext): ~15 tok/s auf M4 Max mit mlx-lm 0.21+ laut
[HF-Model-Card](https://huggingface.co/divinetribe/gemma-4-31b-it-abliterated-4bit-mlx);
Agent-12 des Maintainers auf M5 Max 128 GB: 11/12 easy in 92 s, 8/8 hard
in 348 s, 26 tok/s. Kein exakter oMLX-Benchmark zu diesem Namen gefunden —
oMLX-Treffer waren andere Builds (Huihui-oQ8e, 8bit, Heretic) und wurden
bewusst nicht übernommen. Details:
[benchmarks/2026-12-21](benchmarks/2026-12-21/README.md#gemma-4-31b--externe-werte-exakt-dieses-modell).

## Archiv-Regel (gilt für jedes Update)

Die Modelle eines Altstands waren damals real im Einsatz. Deshalb wird bei
**jedem** Update zuerst der komplette bisherige Stand — README(s), Grafiken,
Daten — in einen beschrifteten Unterordner kopiert, bevor er ersetzt wird:

```
archive/<YYYY-MM-DD>__<slug>/     z. B. archive/2026-10-24__local-ai-setup/
```

Datum = Veröffentlichungsdatum des Altstands (letzter Commit dieses Stands),
Slug = sprechende Bezeichnung des Setups. Jeder Archiv-Ordner bekommt eine
`ARCHIVE.md` mit Provenienz (Commits, Daten, Dateiliste, SHA-256).
Archivierte Stände werden **nie nachträglich korrigiert** — Zeitdokument,
keine Schönfärberei. Index: [archive/README.md](archive/README.md).

Erster Fall: [Local AI Setup — 10/2026](archive/2026-10-24__local-ai-setup/README.md)
(Stand 24.10.2026, oMLX/MLX-Workflow mit OptiQ-Beispiel), ersetzt durch dieses
Update vom 21.12.2026.

## Daten & Grafik

- [data/models.json](data/models.json) — Roster + KC-Routing, Single Source of Truth
- [data/benchmarks-2026-12-21.json](data/benchmarks-2026-12-21.json) — Benchmark-Rohdaten
- [assets/kc-local-ai-overview-2026-12.svg](assets/kc-local-ai-overview-2026-12.svg) —
  Übersichtsgrafik im KC-Design-System v2.0 (Canvas `#04080c`, Cyan `#00e5ff`,
  Green `#00ffbb`, Gold `#d4af37`, Violet `#8b5cf6`, Blue `#3b82f6`)
- [assets/kc-local-ai-stack-2026-12.svg](assets/kc-local-ai-stack-2026-12.svg) —
  Aktueller Stack als lesbare Grafik (Tabelle zusätzlich als Text im README)
- [assets/kc-local-ai-disciplines-2026-12.svg](assets/kc-local-ai-disciplines-2026-12.svg) —
  Stärke-Disziplinen als lesbare Grafik
- [docs/index.html](docs/index.html) — interaktive ECharts-Version der Benchmarks
