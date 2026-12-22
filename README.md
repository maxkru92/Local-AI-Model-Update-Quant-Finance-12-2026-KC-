# Krupp Capital — Local AI Setup · 12/2026

[English](README.en.md) · M3 Max (30c), 36 GB · Kapitsa + oMLX ·
Benchmarks 21.12.2026

![KC Local AI Stack Übersicht](assets/kc-local-ai-hero-toks-2026-12.svg)

- **Qwen3.6** führt: Agent-Ready **96**, 9/9 Tools, 189.9 tok/s, MMLU 88/100.
- **Qwen4** bringt Kontext (87), **Nemotron Lightning** führt aus (86),
  **Dory** wacht als 3.3-GB-Sentinel (72).
- **Glimmer + Gemma** denken tief und langsam — Second Opinion, Research.

## Aktueller Stack

![Aktueller Stack](assets/kc-local-ai-stack-2026-12.svg)

## Stärke-Disziplinen

![Stärke-Disziplinen](assets/kc-local-ai-disciplines-2026-12.svg)

## Benchmarks, kurz

| Lane | Ergebnis |
|---|---|
| Kapitsa Agent-Ready | Qwen3.6 **96** · Qwen4 87 · Lightning 86 · Dory 72 |
| Kapitsa Speed | 189.9 · 91.5 · 135.6 · 63.4 tok/s |
| oMLX TG 1k/4k | Qwen3.6 91.1/84.6 · Qwen4 81.7/46.9 · Glimmer 16.1/15.6 tok/s |
| Gemma (extern) | ~15 tok/s M4 Max · Agent-12 11/12 + 8/8, 26 tok/s M5 Max |

Kapitsa ≠ oMLX (andere Engine/Decoding), Gemma extern und nicht
vergleichbar. Details + Rohdaten:
[benchmarks/2026-12-21](benchmarks/2026-12-21/README.md) ·
[data/](data/) · [interaktive Charts](docs/index.html)

## Governance

Kein Modell hat Signal- oder Execution-Autorität — Trading ist für alle
**Support**. Pricer, Risk-Engine und Trader entscheiden.

Früherer Stand: [Local AI Setup — 10/2026](archive/2026-10-24__local-ai-setup/README.md)
