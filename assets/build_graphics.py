#!/usr/bin/env python3
"""Unified KC graphics for the Local AI repo.

Single source of truth: ../data/models.json (roster, role, routing,
short name, fixed model color) + ../data/benchmarks-2026-12-21.json.
One header/footer system, KC tokens v2.0, tabular mono numbers.
Run: python3 assets/build_graphics.py
"""
import json
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
MODELS = json.loads((ROOT / "data/models.json").read_text())["models"]
BY_ID = {m["id"]: m for m in MODELS}
C = dict(canvas="#04080c", panel="#0a1218", panel2="#0e1820", border="#16242e",
         track="#101c26", text="#c8d6dc", strong="#e6f1f5", dim="#8fa3ad",
         muted="#5a7280", cyan="#00e5ff", gold="#d4af37")
F = "Inter, 'Segoe UI', Arial, sans-serif"
M = "'JetBrains Mono', 'SF Mono', Consolas, monospace"
W = 1600


class Svg:
    def __init__(self, h, label):
        self.h, self.s = h, [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" '
                             f'viewBox="0 0 {W} {h}" role="img" aria-label="{escape(label)}">']
        self.rect(0, 0, W, h, C["canvas"], rx=0)

    def rect(self, x, y, w, h, fill, stroke=None, rx=6, dash=None, opacity=None):
        st = f' stroke="{stroke}" stroke-width="1"' if stroke else ""
        d = f' stroke-dasharray="{dash}"' if dash else ""
        o = f' fill-opacity="{opacity}"' if opacity else ""
        self.s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"{st}{d}{o}/>')

    def text(self, x, y, t, size=20, fill=None, weight=400, anchor="start", font=F, spacing=None):
        ls = f' letter-spacing="{spacing}"' if spacing else ""
        self.s.append(f'<text x="{x}" y="{y}" fill="{fill or C["text"]}" font-family="{font}" '
                      f'font-size="{size}" font-weight="{weight}" text-anchor="{anchor}"{ls}>{escape(t)}</text>')

    def line(self, x1, y1, x2, y2):
        self.s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{C["border"]}" stroke-width="1"/>')

    def header(self, title, sub):
        self.text(48, 62, "KRUPP CAPITAL", 24, C["strong"], 700, spacing="2")
        self.text(320, 62, "· LOCAL AI STACK", 24, C["cyan"], 700, spacing="2")
        self.text(1552, 62, "BENCHMARK 21.12.2026", 14, C["gold"], 700, "end", spacing="2")
        self.text(48, 112, title, 34, C["strong"], 700)
        self.text(48, 146, sub, 19, C["dim"])
        self.line(48, 168, 1552, 168)

    def footer(self, takeaway, source="SOURCE  Benchmark 21.12.2026 · data/models.json"):
        y = self.h - 76
        self.rect(0, y, W, 76, C["panel2"], rx=0)
        self.line(0, y, W, y)
        self.text(48, y + 47, takeaway, 18, C["text"], 600)
        self.text(1552, y + 47, source, 14, C["muted"], 400, "end", font=M)

    def model_label(self, x, y, m, size=22):
        """Color chip + short name + exact id — identical in every graphic."""
        self.rect(x, y - 18, 8, 44, m["color"], rx=3)
        self.text(x + 24, y, m["short_name"], size, C["strong"], 600)
        self.text(x + 24, y + 24, m["id"], 14, C["muted"], 400, font=M)

    def save(self, name):
        self.s.append("</svg>")
        (ROOT / "assets" / name).write_text("\n".join(self.s) + "\n")
        print(name)


def bar(g, bx, y, val, color, label, sub=None, dash=None, opacity=None, maxv=200.0, bw=560):
    g.rect(bx, y, bw, 26, C["track"], rx=5)
    g.rect(bx, y, max(8, bw * val / maxv), 26, color, rx=5, dash=dash, opacity=opacity)
    g.text(bx + bw + 16, y + 21, label, 21, color, 700, font=M)
    if sub:
        g.text(bx, y + 52, sub, 15, C["muted"], font=M)


# ---------- Hero: Generation tok/s, Kapitsa vs oMLX ----------
g = Svg(900, "Generation tok/s: Kapitsa links, oMLX rechts, gleiche Skala")
g.header("Generation — Tokens pro Sekunde",
         "Gleicher Messwert, zwei Engines · gleiche Skala 0–200 tok/s · M3 Max, 36 GB")
for x, title, sub in [(48, "KAPITSA — GENERATION (tok/s)", "Speed Lane · ein Wert je Modell"),
                      (816, "oMLX — GENERATION (TG tok/s)", "Breadth Lane · Code (Python), PP 1k/4k → TG 128")]:
    g.rect(x, 192, 736, 612, C["panel"], C["border"], rx=10)
    g.text(x + 32, 240, title, 21, C["cyan"], 700, spacing="1.5")
    g.text(x + 32, 268, sub, 16, C["dim"])
kap = [("qwen3.6-35b-a3b-4bit", 189.9, "DFlash2 · Agent-Ready 96 · 9/9 Tools"),
       ("nemotron-3.5-lightning-nvfp4", 135.6, "Standard · Agent-Ready 86 · 7/9 Tools"),
       ("nace-ai--Qwen4-35B-A3B-MLX-4bit", 91.5, "MTP · Agent-Ready 87 · 7/9 Tools"),
       ("nemotron-labs-dory1.0-4b-nvfp4", 63.4, "Standard · Median, 3 Läufe · 3.3 GB")]
y = 316
for mid, val, sub in kap:
    m = BY_ID[mid]
    g.model_label(80, y, m, 20)
    bar(g, 80, y + 38, val, m["color"], f"{val:.1f}", sub)
    y += 122
g.rect(848, 282, 18, 14, C["text"], rx=3); g.text(874, 295, "1k Kontext (Modellfarbe)", 15, C["dim"])
g.rect(1130, 282, 18, 14, C["text"], rx=3, opacity=0.4); g.text(1156, 295, "4k Kontext (40 %)", 15, C["dim"])
omlx = [("qwen3.6-35b-a3b-4bit", 91.1, 84.6, "PP 1,242/1,254 · Peak 19.4/20.1 GB · MMLU 88/100"),
        ("nace-ai--Qwen4-35B-A3B-MLX-4bit", 81.7, 46.9, "PP 754/815 · Peak 22.3/22.5 GB · MTP"),
        ("Muse-Glimmer-1.5-30B-Uncensored-oQ4e", 16.1, 15.6, "PP 164/159 · Peak 16.2/16.4 GB · dense")]
y = 348
for mid, v1, v4, sub in omlx:
    m = BY_ID[mid]
    g.model_label(848, y, m, 20)
    bar(g, 848, y + 36, v1, m["color"], f"{v1:.1f}")
    bar(g, 848, y + 70, v4, m["color"], f"{v4:.1f}", sub, opacity=0.4)
    y += 140
m = BY_ID["gemma-4-31b-it-abliterated-4bit-mlx"]
g.model_label(848, y, m, 20)
bar(g, 848, y + 36, 15, m["color"], "~15", "extern: M4 Max, HF-Card — kein eigener oMLX-Lauf", dash="5 4")
g.footer("TAKEAWAY  Kapitsa liefert Speed, oMLX Breite — Engine/Decoding verschieden, Werte nicht 1:1 vergleichbar.")
g.save("kc-local-ai-hero-toks-2026-12.svg")

# ---------- Aktueller Stack ----------
stack = [("qwen3.6-35b-a3b-4bit", "Kapitsa + oMLX", "Daily Driver", ["Agent-Ready 96 · 9/9 Tools", "189.9 tok/s (Kapitsa)"]),
         ("nace-ai--Qwen4-35B-A3B-MLX-4bit", "Kapitsa + oMLX", "Long-Context-Kandidat", ["Agent-Ready 87 · 7/9 Tools", "91.5 tok/s (Kapitsa, MTP)"]),
         ("nemotron-3.5-lightning-nvfp4", "Kapitsa", "Agent Execution Layer", ["Agent-Ready 86 · 7/9 Tools", "135.6 tok/s"]),
         ("nemotron-labs-dory1.0-4b-nvfp4", "Kapitsa", "Sentinel / Router", ["Agent-Ready 72 · 5/9 Tools", "63.4 tok/s (Median) · 3.3 GB"]),
         ("Muse-Glimmer-1.5-30B-Uncensored-oQ4e", "oMLX", "Deep Second Opinion", ["16.1 tok/s TG (1k) · 15.6 (4k)", "16.2 GB Peak"]),
         ("gemma-4-31b-it-abliterated-4bit-mlx", "oMLX", "Researcher / Erklärer", ["extern: ~15 tok/s (M4 Max)", "Agent-12 11/12 + 8/8 · 26 tok/s"])]
g = Svg(980, "Aktueller Stack — Modelle, Runtime, Rolle, Benchmark 21.12.2026")
g.header("Aktueller Stack", "Local AI Setup — 12/2026 · M3 Max (30c), 36 GB · eigene Benchmarks 21.12.2026, Gemma extern")
for label, x in [("MODELL", 48), ("RUNTIME", 640), ("ROLLE BEI KC", 880), ("BENCHMARK 21.12.2026", 1180)]:
    g.text(x, 208, label, 16, C["cyan"], 700, spacing="1.5")
g.line(48, 224, 1552, 224)
y = 224
for i, (mid, runtime, role, bench) in enumerate(stack):
    if i % 2 == 0:
        g.rect(48, y + 4, 1504, 96, C["panel"], rx=8)
    g.model_label(48, y + 46, BY_ID[mid])
    g.text(640, y + 62, runtime, 21)
    g.text(880, y + 62, role, 21)
    for j, ln in enumerate(bench):
        g.text(1180, y + 44 + j * 28, ln, 20, C["dim"], font=M)
    y += 104
    g.line(48, y, 1552, y)
g.footer("TAKEAWAY  Qwen3.6 führt, Qwen4 bringt Kontext, Nemotron führt aus, Dory wacht, Glimmer + Gemma denken tief.")
g.save("kc-local-ai-stack-2026-12.svg")

# ---------- Stärke-Disziplinen ----------
notes = {("nemotron-labs-dory1.0-4b-nvfp4", 0): "Support (Vorfilter)",
         ("nemotron-labs-dory1.0-4b-nvfp4", 1): "Support (Kleinteile)",
         ("nemotron-labs-dory1.0-4b-nvfp4", 3): "Primär (Sentinel)",
         ("Muse-Glimmer-1.5-30B-Uncensored-oQ4e", 0): "Support (Sparring)",
         ("Muse-Glimmer-1.5-30B-Uncensored-oQ4e", 1): "Primär (Review)"}
g = Svg(940, "Stärke-Disziplinen — Quant Trading, Quant Coding, Quant Analyse, Agent Ops")
g.header("Stärke-Disziplinen", "KC-Routing, qualitativ — kein Score, kein Benchmark · Primär = erste Wahl · Support = zuarbeiten/prüfen")
xs = [48, 560, 820, 1080, 1340]
for label, x in zip(["MODELL", "QUANT TRADING", "QUANT CODING", "QUANT ANALYSE", "AGENT / OPS"], xs):
    g.text(x if x == 48 else x + 110, 208, label, 16, C["cyan"], 700,
           "start" if x == 48 else "middle", spacing="1.5")
g.line(48, 224, 1552, 224)
y = 224
for i, m in enumerate(MODELS):
    if i % 2 == 0:
        g.rect(48, y + 4, 1504, 88, C["panel"], rx=8)
    g.model_label(48, y + 44, m)
    for k, (x, v) in enumerate(zip(xs[1:], m["routing"])):
        cx = x + 110
        label = notes.get((m["id"], k), {2: "Primär", 1: "Support", 0: "—"}[v])
        if v == 0:
            g.text(cx, y + 58, "—", 24, C["muted"], 400, "middle")
        elif v == 2:
            w = max(170, len(label) * 13 + 36)
            g.rect(cx - w / 2, y + 24, w, 48, m["color"], rx=8)
            g.text(cx, y + 56, label.upper(), 18, C["canvas"], 700, "middle", spacing="0.5")
        else:
            w = max(170, len(label) * 12 + 36)
            g.rect(cx - w / 2, y + 24, w, 48, C["panel2"], m["color"], rx=8)
            g.text(cx, y + 56, label.upper(), 17, m["color"], 700, "middle", spacing="0.5")
    y += 96
    g.line(48, y, 1552, y)
g.footer("TAKEAWAY  Trading bleibt Support für alle — Pricer, Risk-Engine und Trader entscheiden, kein Modell tradet.")
g.save("kc-local-ai-disciplines-2026-12.svg")

# ---------- Übersicht ----------
g = Svg(900, "KC Local AI Stack Übersicht — Roster, Rolle, Routing")
g.header("Local AI Stack — Übersicht", "Sechs Modelle, zwei Engines · Farbe = Modell, überall gleich · Routing qualitativ")
y = 220
for i, m in enumerate(MODELS):
    if i % 2 == 0:
        g.rect(48, y, 1504, 88, C["panel"], rx=8)
    g.model_label(72, y + 40, m)
    g.text(700, y + 52, " + ".join(m["runtimes"]), 20, C["dim"])
    g.text(980, y + 52, m["role"], 21)
    for k, v in enumerate(m["routing"]):
        cx = 1330 + k * 52
        if v == 2:
            g.rect(cx - 16, y + 28, 32, 32, m["color"], rx=6)
        elif v == 1:
            g.rect(cx - 16, y + 28, 32, 32, C["panel2"], m["color"], rx=6)
        else:
            g.text(cx, y + 54, "—", 20, C["muted"], 400, "middle")
    y += 96
g.text(1330, y + 8, "Trading · Coding · Analyse · Agent/Ops", 15, C["muted"], 400, "middle")
g.footer("TAKEAWAY  Gefüllt = Primär, Outline = Support — Trading gedeckelt, kein Modell hat Execution-Autorität.")
g.save("kc-local-ai-overview-2026-12.svg")
