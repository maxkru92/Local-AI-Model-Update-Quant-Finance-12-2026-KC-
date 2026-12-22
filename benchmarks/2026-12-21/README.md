# Benchmark — 21.12.2026 · M3 Max (30c), 36 GB

Eigene Läufe von Maximilian Krupp, Paket „Benchmark Test Local AI
21.12.2026“. Hardware laut oMLX-Exporten: Apple M3 Max (30 GPU-Kerne),
36 GB RAM, oMLX v0.8.8, macOS 27.2.1. Rohdaten maschinenlesbar:
[`data/benchmarks-2026-12-21.json`](../../data/benchmarks-2026-12-21.json).
Übersicht: [README](../../README.md).

## Kapitsa — Agent-Ready Score + Results (6 Läufe)

Agent-Ready Score laut Kapitsa: Tool Calls 40 · einen 32K-Prompt lesen 20 ·
Writing 20 · Context in Memory 20. Kontext im Test: 66K.

| Modell | Score | Bewertung | Tool Calls | 32K Prompt | Writing |
|---|---:|---|---:|---:|---:|
| qwen3.6-35b-a3b-4bit | **96** | Agent-ready | 9/9 | 34 s | 204 tok/s |
| nace-ai--Qwen4-35B-A3B-MLX-4bit | 87 | Agent-ready | 7/9 | 32 s | 91 tok/s |
| nemotron-3.5-lightning-nvfp4 | 86 | Agent-ready | 7/9 | 36 s | 125 tok/s |
| nemotron-labs-dory1.0-4b-nvfp4 | 72 | Good for agents | 5/9 | 1.1 min | 49 tok/s |

| Modell | Generation | Prefill | TTFT | Tool Calling | Peak Memory | Decoding |
|---|---:|---:|---:|---|---:|---|
| qwen3.6-35b-a3b-4bit | 189.9 tok/s | 1,404 tok/s | 2.9 s | Pass | 20.9 GB | DFlash2 |
| nemotron-3.5-lightning-nvfp4 | 135.6 tok/s | 1,215 tok/s | 3.4 s | Pass | 18.5 GB | Standard |
| nace-ai--Qwen4-35B-A3B-MLX-4bit | 91.5 tok/s | 1,098 tok/s | 3.8 s | Pass | 21.8 GB | MTP |
| nemotron-labs-dory1.0-4b-nvfp4 (Lauf 1) | 63.6 tok/s | 688 tok/s | 6.1 s | Pass | 3.3 GB | Standard |
| nemotron-labs-dory1.0-4b-nvfp4 (Lauf 2) | 63.4 tok/s | 668 tok/s | 6.3 s | Pass | 3.3 GB | Standard |
| nemotron-labs-dory1.0-4b-nvfp4 (Lauf 3) | 62.3 tok/s | 715 tok/s | 5.9 s | Pass | 3.3 GB | Standard |

Dory-Median: 63.4 tok/s Generation, 688 tok/s Prefill, 6.1 s TTFT.
Quelle: Screenshot „Kapitsa Modelle - Benchmark Test - 21.12.2026.png“
(SHA-256 `11a13e7073d5df2970dcd669b0721243fb372f3554edc6e6e0e222532c94ae59`),
Werte hier transkribiert. Writing-tok/s (Agent-Ready-Teiltest) und
Generation-tok/s (Results) sind verschiedene Messungen und stehen deshalb
nebeneinander, nicht gegeneinander.

## oMLX — Durchsatz & Genauigkeit

Kontext: Code (Python). PP = Prefill-Tokens, TG = generierte Tokens.

### qwen3.6-35b-a3b-4bit (Engine: Auto)

| Test | TTFT | TPOT | PP tok/s | TG tok/s | E2E | Throughput | Peak |
|---|---:|---:|---:|---:|---:|---:|---:|
| PP 1024 / TG 128 | 824.2 ms | 11.1 ms | 1,242.4 | 91.1 | 2.2 s | 516.7 | 19.4 GB |
| PP 4096 / TG 128 | 3,266.1 ms | 11.9 ms | 1,254.1 | 84.6 | 4.8 s | 883.8 | 20.1 GB |

Batch (TG tok/s): 1× 91.1 · 2× 132.1 (1.45×) · 4× 195.5 (2.15×).
Genauigkeit: **MMLU 88.0 % (88/100)**, Dauer 755.1 s. Einziger
Genauigkeits-Lauf im Paket — kein Vergleichswert für andere Modelle.

### nace-ai--Qwen4-35B-A3B-MLX-4bit (Lightning MTP)

| Test | TTFT | PP tok/s | TG tok/s | Peak | oMLX-Seite |
|---|---:|---:|---:|---:|---|
| 1k Kontext | 1,359 ms | 753.8 | 81.7 | 22.3 GB | https://omlx.ai/benchmarks/performance/g0xxz7km |
| 4k Kontext | 5,028 ms | 814.7 | 46.9 | 22.5 GB | https://omlx.ai/benchmarks/performance/lge1ubur |

Batch (TG tok/s): 1× 81.7 · 2× 67.1 (0.82×) · 4× 94.0 (1.15×).
Auffällig: TG bricht bei 4k um 43 % ein, Batch 2× ist langsamer als 1×.
Metadaten-Widerspruch: Die oMLX-Beschreibung nennt das Modell „8bit“,
der Name sagt `MLX-4bit` — hier markiert statt geglättet.

### Muse-Glimmer-1.5-30B-Uncensored-oQ4e

| Test | TTFT | PP tok/s | TG tok/s | Peak | oMLX-Seite |
|---|---:|---:|---:|---:|---|
| 1k Kontext | 6,253 ms | 163.8 | 16.1 | 16.2 GB | https://omlx.ai/benchmarks/performance/2jfr1n3z |
| 4k Kontext | 25,726 ms | 159.2 | 15.6 | 16.4 GB | https://omlx.ai/benchmarks/performance/9necqig1 |

Batch (TG tok/s): 1× 16.1 · 2× 29.7 (1.84×) · 4× 52.2 (3.24×) —
skaliert am besten im Batch, bleibt absolut aber das langsamste Modell:
dichtes 30B ohne Draft. Rolle ist Urteil, nicht Durchsatz.

## Gemma-4-31B — externe Werte, exakt dieses Modell

Kein eigener Lauf im Paket vom 21.12.2026. Auf Maximilians Wunsch wurden
externe Benchmarks **nur** für den exakten Namen übernommen:
`divinetribe/gemma-4-31b-it-abliterated-4bit-mlx` auf Hugging Face —
4-bit-MLX-Quantisierung von `null-space/gemma-4-31b-it-abliterated`
(BF16), 4-bit affine, group size 64, MLX safetensors, 17.3 GB,
31B dense, 128K Kontext.
Quelle: https://huggingface.co/divinetribe/gemma-4-31b-it-abliterated-4bit-mlx

| Messung | Wert | Hardware / Setup | Quelle |
|---|---:|---|---|
| Throughput | ~15 tok/s | M4 Max, mlx-lm 0.21+ | HF-Model-Card des exakten Modells |
| Agent-12 easy | 11/12 in 92 s | M5 Max, 128 GB, Agent-12-Harness | Maintainer (claude-code-local) |
| Agent-12 hard | 8/8 in 348 s | M5 Max, 128 GB, Agent-12-Harness | Maintainer (claude-code-local) |
| Agent-12 Speed | 26 tok/s | M5 Max, 128 GB | Maintainer (claude-code-local) |

Agent-12-Quelle: https://github.com/nicedreamzapp/claude-code-local/blob/HEAD/docs/FULL-GUIDE.md
und https://nicedreamzapp.github.io/claude-code-local/which-local-model-claude-code/
— letztere Seite nennt in derselben Tabelle die exakte HF-ID
`divinetribe/gemma-4-31b-it-abliterated-4bit-mlx` für „Gemma 4 31B, 4-bit“.
Agent-12 läuft in einem eigenen schlanken Harness (Temperatur 0, frische
Sandbox pro Task), nicht in Claude Code und nicht in oMLX — Werte sind
deshalb nicht mit den KC-oMLX-Läufen vom 21.12.2026 vergleichbar.

**oMLX:** Kein Benchmark zum exakten Namen
`gemma-4-31b-it-abliterated-4bit-mlx` auf omlx.ai gefunden (Suche
22.12.2026). Gefundene oMLX-Läufe waren andere Builds —
`Huihui-gemma-4-31B-it-abliterated-v2-oQ8e-mtp`, `gemma-4-31b-it-8bit`,
`gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit` — und wurden bewusst
**nicht** übernommen. Ebenso ausgeschlossen:
`divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx` (huihui-ais
Abliteration statt null-spaces, trotz gleicher Größe).

Hinweis zur HF-Card: Sie nennt 17.3 GB und zugleich „~16 GB on disk“ —
beide Angaben stehen so in der Card; hier wird 17.3 GB als
Hub-Gesamtgröße geführt.

## Nicht enthalten (eigene Läufe)

- **gemma-4-31b-it-abliterated-4bit-mlx**: kein eigener Lauf im Paket,
  nur die externen Werte oben.
- Nemotron-Modelle und Dory wurden nur in Kapitsa gemessen, Glimmer nur in
  oMLX. Nur Qwen3.6 und Qwen4 haben Werte aus beiden Engines.

## Vergleichbarkeit — ehrlich

- Kapitsa- und oMLX-Zahlen sind **nicht 1:1 vergleichbar**: andere Engine,
  anderes Decoding (DFlash2 / MTP / Standard), anderer Testaufbau
  (Kapitsa Agent-Ready mit 66K-Kontext vs. oMLX PP 1k/4k → TG 128).
- Der Agent-Ready Score ist Kapitsas Komposit (40/20/20/20), kein KC-Score
  und keine Qualitätsmessung der Antworten.
- Ein Lauf pro Konfiguration, außer Dory (3 Läufe, eng beieinander).
  Keine Streuungsangabe möglich.
- Peak-Memory-Werte stammen aus den jeweiligen Engine-Exporten und sind
  engine-spezifisch definiert.

## Quellen-Dateien (Paket vom 21.12.2026)

| Datei | SHA-256 |
|---|---|
| Kapitsa Modelle - Benchmark Test - 21.12.2026.png | `11a13e7073d5df2970dcd669b0721243fb372f3554edc6e6e0e222532c94ae59` |
| oMLX Benchmark Tests - Durchsatz & Genauigkeit - 21.12.2026.txt | `57a1aa617902ad3b8b917a9d59d15dc9b6db3e61853a20824905fbdef2701dbb` |
| Muse-Glimmer-1.5-30B-Uncensored-oQ4e on M3 Max (30c).md (4k) | `05d823c448e43f41840c136c8214110af135a293905cb64cec46c0ca3f3198aa` |
| Muse-Glimmer-1.5-30B-Uncensored-oQ4e on M3 Max (30c) (1).md (1k) | `a3fbafd709657c6531523359c409719653909a7702266a54d53399cb1611921e` |
| nace-ai--Qwen4-35B-A3B-MLX-4bit on M3 Max (30c).md (4k) | `51aae4a93b61ea479c3fd93c2e5d4fce9e6388b5740c4901503dc122028d2fd5` |
| nace-ai--Qwen4-35B-A3B-MLX-4bit on M3 Max (30c) (1).md (1k) | `98a62675e073ac95c0e77fd3f2c42ba1b23ad95f82d251d0638adce2f886b124` |
