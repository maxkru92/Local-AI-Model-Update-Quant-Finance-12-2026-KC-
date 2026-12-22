# Krupp Capital — Local AI Setup · 12/2026

[Deutsch](README.md) · M3 Max (30c), 36 GB · Kapitsa + oMLX ·
Benchmarks 2026-12-21

![KC Local AI Stack overview](assets/kc-local-ai-hero-toks-2026-12.svg)

- **Qwen3.6** leads: Agent-Ready **96**, 9/9 tools, 189.9 tok/s, MMLU 88/100.
- **Qwen4** brings context (87), **Nemotron Lightning** executes (86),
  **Dory** watches as a 3.3 GB sentinel (72).
- **Glimmer + Gemma** think deep and slow — second opinion, research.

## Current stack

![Current stack](assets/kc-local-ai-stack-2026-12.svg)

## Strength disciplines

![Strength disciplines](assets/kc-local-ai-disciplines-2026-12.svg)

## Benchmarks, briefly

| Lane | Result |
|---|---|
| Kapitsa Agent-Ready | Qwen3.6 **96** · Qwen4 87 · Lightning 86 · Dory 72 |
| Kapitsa speed | 189.9 · 91.5 · 135.6 · 63.4 tok/s |
| oMLX TG 1k/4k | Qwen3.6 91.1/84.6 · Qwen4 81.7/46.9 · Glimmer 16.1/15.6 tok/s |
| Gemma (external) | ~15 tok/s M4 Max · Agent-12 11/12 + 8/8, 26 tok/s M5 Max |

Kapitsa ≠ oMLX (different engine/decoding); Gemma numbers are external
and not comparable. Details + raw data:
[benchmarks/2026-12-21](benchmarks/2026-12-21/README.md) ·
[data/](data/) · [interactive charts](docs/index.html)

## Governance

No model has signal or execution authority — trading is **Support** for
all of them. Pricer, risk engine and trader decide.

Previous state: [Local AI Setup — 10/2026](archive/2026-10-24__local-ai-setup/README.md)
