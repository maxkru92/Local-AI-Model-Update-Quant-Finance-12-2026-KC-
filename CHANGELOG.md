# Changelog

## 2026-12-21 — Local AI Setup — 12/2026

- Neuer Stack dokumentiert: Kapitsa Speed Lane (Qwen3.6, Qwen4,
  Nemotron-3.5 Lightning, Nemotron Dory 1.0) + oMLX Breadth Lane
  (Qwen3.6, Qwen4, Muse Glimmer 1.5, Gemma-4-31B).
- Eigene Benchmarks vom 21.12.2026 auf dem M3 Max (36 GB) aufgenommen:
  Kapitsa Agent-Ready Score + Generation/Prefill/TTFT/Peak, oMLX
  Durchsatz (1k/4k, Batch 1×/2×/4×) und MMLU für Qwen3.6.
  Details: `benchmarks/2026-12-21/`, Rohdaten: `data/benchmarks-2026-12-21.json`.
- Übersichtsgrafik im KC-Design-System v2.0:
  `assets/kc-local-ai-overview-2026-12.svg` (Benchmark + Stärke-Disziplinen
  Quant Trading / Quant Coding / Quant Analyse / Agent-Ops).
- Stärke-Disziplinen je Modell als qualitative KC-Routing-Einschätzung;
  Quant Trading für alle Modelle auf Support gedeckelt, kein Modell hat
  Signal- oder Execution-Autorität.
- Altstand vom 24.10.2026 byte-identisch archiviert:
  `archive/2026-10-24__local-ai-setup/` (Local AI Setup — 10/2026).
  Archiv-Regel für alle künftigen Updates in `archive/README.md` festgehalten.
- README jetzt Deutsch (Vollversion) + `README.en.md` (English summary),
  statt EN+DE in einer Datei. Die alte OptiQ-Darstellung ist nur noch im
  Archiv — OptiQ ist ein Quantisierungs-Toolkit, keines der aktuellen
  Modelle ist ein OptiQ-Build.
- Interaktive ECharts-Version der Benchmarks: `docs/index.html`.
- Offen markiert: oMLX-Metadaten nennen Qwen4 „8bit“ trotz `MLX-4bit` im Namen.
- Nachtrag 22.12.2026: Gemma-4-31B bleibt im Roster. Externe Benchmarks
  nur zum exakten Modell `divinetribe/gemma-4-31b-it-abliterated-4bit-mlx`
  ergänzt (~15 tok/s M4 Max laut HF-Card; Agent-12 11/12 easy, 8/8 hard,
  26 tok/s auf M5 Max). Kein exakter oMLX-Benchmark zu diesem Namen
  gefunden; andere Builds (Huihui, 8bit, Heretic) bewusst ausgeschlossen.
- Nachtrag 22.12.2026: „Aktueller Stack“ und „Stärke-Disziplinen“ zusätzlich
  als gut lesbare KC-Grafiken eingebunden
  (`assets/kc-local-ai-stack-2026-12.svg`,
  `assets/kc-local-ai-disciplines-2026-12.svg`); Tabellen bleiben als
  aufklappbarer Text im README erhalten.
