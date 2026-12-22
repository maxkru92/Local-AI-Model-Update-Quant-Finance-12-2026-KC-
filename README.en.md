# Krupp Capital — Local AI Setup · 12/2026

**Quant trading · quant coding · quant analysis — local on Apple Silicon.**
As of **2026-12-21** · Hardware: **Apple M3 Max (30 GPU cores), 36 GB RAM** ·
Runtimes: **Kapitsa** (speed lane) + **oMLX** (breadth lane)

[Deutsche Vollversion](README.md) · [Benchmark details](benchmarks/2026-12-21/README.md) ·
[Archive of previous setups](archive/README.md) · [Changelog](CHANGELOG.md)

![KC Local AI stack overview — benchmark 2026-12-21](assets/kc-local-ai-overview-2026-12.svg)

## The picture in 30 seconds

- **Qwen3.6-35B-A3B is the daily driver.** Kapitsa Agent-Ready **96**, the only
  **9/9 tool calls**, 189.9 tok/s generation (DFlash2). On oMLX: 91.1 tok/s
  (1k), 84.6 tok/s (4k), MMLU **88/100**.
- **Qwen4-35B-A3B is the long-context candidate.** Agent-Ready 87 (7/9);
  oMLX 81.7 tok/s at 1k, dropping to 46.9 tok/s at 4k.
- **Nemotron-3.5 Lightning executes.** Agent-Ready 86 (7/9), 135.6 tok/s —
  the execution layer for long tool loops, not the deep-reasoning brain.
- **Nemotron Dory 1.0 (4B) watches.** Agent-Ready 72 (5/9), 3.3 GB peak —
  always-on sentinel/router.
- **Muse Glimmer 1.5 30B argues back.** Only 16.1 tok/s on oMLX, but dense
  and multimodal — the deep second opinion for model critique.
- **Gemma-4-31B stays** on the roster as researcher/explainer. No own run in
  the 2026-12-21 package, but exact external numbers for the same model
  (`divinetribe/gemma-4-31b-it-abliterated-4bit-mlx`): **~15 tok/s on M4 Max**
  (HF model card, mlx-lm 0.21+) and **Agent-12: 11/12 easy, 8/8 hard,
  26 tok/s on M5 Max** (maintainer measurement). No exact oMLX benchmark
  under this name was found; oMLX hits were other builds and were excluded.

> **Governance, non-negotiable:** no local model has signal or execution
> authority. Quant trading is deliberately capped at **Support** for every
> model — briefings, pre-mortems, journaling, structure critique.
> Deterministic pricers, the risk engine and the trader decide.

## Strength disciplines

KC routing is a qualitative assessment from real use plus benchmarks —
**not a score**. Primary = first choice, Support = assist/review, — = don't.

| Model | Quant Trading | Quant Coding | Quant Analysis | Agent / Ops |
|---|---|---|---|---|
| Qwen3.6-35B-A3B | Support | **Primary** | **Primary** | **Primary** |
| Qwen4-35B-A3B | Support | **Primary** | **Primary** | Support |
| Nemotron-3.5 Lightning | Support | Support | Support | **Primary** |
| Nemotron Dory 1.0 4B | Support (prefilter) | Support (small fixes) | — | **Primary** (sentinel) |
| Muse Glimmer 1.5 30B | Support (sparring) | **Primary** (review) | **Primary** | Support |
| Gemma-4-31B | Support | Support | **Primary** | — |

Full benchmark tables, caveats (Kapitsa vs. oMLX values are not directly
comparable — different engines/decoding), model cards and source hashes are
in the [German full version](README.md) and
[benchmarks/2026-12-21](benchmarks/2026-12-21/README.md).
Raw data: [data/benchmarks-2026-12-21.json](data/benchmarks-2026-12-21.json) ·
[data/models.json](data/models.json).

## Archive rule (every update)

The models of a previous setup were really in use at the time. Before any
update replaces the current state, the complete previous state — README(s),
graphics, data — is copied into a labelled subfolder:

```
archive/<YYYY-MM-DD>__<slug>/     e.g. archive/2026-10-24__local-ai-setup/
```

Date = publication date of the archived state (its last commit), slug = a
speaking name for the setup. Each archive folder carries an `ARCHIVE.md`
with provenance (commits, dates, file list, SHA-256). Archived states are
**never edited afterwards**. Index: [archive/README.md](archive/README.md).
First case: [Local AI Setup — 10/2026](archive/2026-10-24__local-ai-setup/README.md),
replaced by this 2026-12-21 update.
