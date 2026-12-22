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


def de(v, dec=1):
    """German number format: 189,9 / 1.242 — used for every value label."""
    s = f"{v:,.{dec}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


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
        self.s.append(f'<text x="48" y="62" font-family="{F}" font-size="24" font-weight="700" letter-spacing="2">'
                      f'<tspan fill="{C["strong"]}">KRUPP CAPITAL</tspan>'
                      f'<tspan fill="{C["cyan"]}"> · LOCAL AI STACK</tspan></text>')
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
g = Svg(1040, "Generation tok/s: Kapitsa links, oMLX rechts, gleiche Skala")
g.header("Speed — Generation (tok/s)",
         "Gleicher Messwert, zwei Engines · gleiche Skala 0–200 · M3 Max, 36 GB")
for x, title, sub in [(48, "KAPITSA — GENERATION (tok/s)", "Ein Wert je Modell · Kontext 66K"),
                      (816, "oMLX — GENERATION (tok/s)", "Zwei Werte je Modell · Kontext 1k/4k, Code (Python)")]:
    g.rect(x, 192, 736, 752, C["panel"], C["border"], rx=10)
    g.text(x + 32, 240, title, 21, C["cyan"], 700, spacing="1.5")
    g.text(x + 32, 268, sub, 16, C["dim"])
kap = [("qwen3.6-35b-a3b-4bit", 189.9, "Agent-Ready 96 · 9/9 Tools · DFlash2"),
       ("nemotron-3.5-lightning-nvfp4", 135.6, "Agent-Ready 86 · 7/9 Tools · Standard"),
       ("nace-ai--Qwen4-35B-A3B-MLX-4bit", 91.5, "Agent-Ready 87 · 7/9 Tools · MTP"),
       ("nemotron-labs-dory1.0-4b-nvfp4", 63.4, "Agent-Ready 72 · 5/9 Tools · Median, 3 Läufe")]
y = 330
for mid, val, sub in kap:
    m = BY_ID[mid]
    g.model_label(80, y, m, 20)
    bar(g, 80, y + 36, val, m["color"], de(val))
    g.text(80, y + 122, sub, 15, C["muted"], font=M)
    y += 152
# Legend swatches in the oMLX model colors themselves (1k full, 4k at 40 %)
omlx_colors = [BY_ID[m]["color"] for m in
               ("qwen3.6-35b-a3b-4bit", "nace-ai--Qwen4-35B-A3B-MLX-4bit",
                "Muse-Glimmer-1.5-30B-Uncensored-oQ4e", "gemma-4-31b-it-abliterated-4bit-mlx")]
for lx, opacity, label in [(848, None, "1k Kontext · Modellfarbe"),
                           (1130, 0.4, "4k Kontext · Modellfarbe 40 %")]:
    for i, col in enumerate(omlx_colors):
        g.rect(lx + i * 11, 282, 11, 14, col, rx=0, opacity=opacity)
    g.text(lx + 54, 295, label, 15, C["dim"])
# legend sits above the row grid; first oMLX row aligns with first Kapitsa row
omlx = [("qwen3.6-35b-a3b-4bit", 91.1, 84.6, "PP 1.242/1.254 · Peak 19,4/20,1 GB · MMLU 88/100"),
        ("nace-ai--Qwen4-35B-A3B-MLX-4bit", 81.7, 46.9, "PP 754/815 · Peak 22,3/22,5 GB · MTP"),
        ("Muse-Glimmer-1.5-30B-Uncensored-oQ4e", 16.1, 15.6, "PP 164/159 · Peak 16,2/16,4 GB · dense")]
y = 330
for mid, v1, v4, sub in omlx:
    m = BY_ID[mid]
    g.model_label(848, y, m, 20)
    bar(g, 848, y + 36, v1, m["color"], de(v1))
    bar(g, 848, y + 70, v4, m["color"], de(v4), sub, opacity=0.4)
    y += 152
m = BY_ID["gemma-4-31b-it-abliterated-4bit-mlx"]
g.model_label(848, y, m, 20)
bar(g, 848, y + 36, 15, m["color"], "~15", "Extern · M4 Max, HF-Card · kein eigener Lauf", dash="5 4")
g.footer("TAKEAWAY  Kapitsa liefert Speed, oMLX Breite — Engine/Decoding verschieden, Werte nicht 1:1 vergleichbar.")
g.save("kc-local-ai-hero-toks-2026-12.svg")

# ---------- Aktueller Stack ----------
stack = [("qwen3.6-35b-a3b-4bit", ["Agent-Ready 96 · 9/9 Tools", "189,9 tok/s · Kapitsa"]),
         ("nace-ai--Qwen4-35B-A3B-MLX-4bit", ["Agent-Ready 87 · 7/9 Tools", "91,5 tok/s · Kapitsa"]),
         ("nemotron-3.5-lightning-nvfp4", ["Agent-Ready 86 · 7/9 Tools", "135,6 tok/s · Kapitsa"]),
         ("nemotron-labs-dory1.0-4b-nvfp4", ["Agent-Ready 72 · 5/9 Tools", "63,4 tok/s · Kapitsa"]),
         ("Muse-Glimmer-1.5-30B-Uncensored-oQ4e", ["Generation 16,1/15,6 tok/s", "Kontext 1k/4k · oMLX"]),
         ("gemma-4-31b-it-abliterated-4bit-mlx", ["Extern ~15 tok/s · M4 Max", "Agent-12 11/12 + 8/8"])]
g = Svg(980, "Aktueller Stack — Modelle, Runtime, Rolle, Benchmark 21.12.2026")
g.header("Stack — Modelle & Rollen", "Local AI Setup 12/2026 · M3 Max, 36 GB · Gemma extern")
for label, x in [("MODELL", 48), ("ENGINE", 640), ("ROLLE", 880), ("MESSWERTE", 1180)]:
    g.text(x, 208, label, 16, C["cyan"], 700, spacing="1.5")
g.line(48, 224, 1552, 224)
y = 224
for i, (mid, bench) in enumerate(stack):
    if i % 2 == 0:
        g.rect(48, y + 4, 1504, 96, C["panel"], rx=8)
    g.model_label(48, y + 46, BY_ID[mid])
    g.text(640, y + 62, " / ".join(BY_ID[mid]["runtimes"]), 21)
    g.text(880, y + 62, BY_ID[mid]["role_de"], 21)
    for j, ln in enumerate(bench):
        g.text(1180, y + 44 + j * 28, ln, 20, C["dim"], font=M)
    y += 104
    g.line(48, y, 1552, y)
g.footer("TAKEAWAY  Qwen3.6 führt, Qwen4 bringt Kontext, Lightning führt aus, Dory wacht, Glimmer + Gemma denken tief.")
g.save("kc-local-ai-stack-2026-12.svg")

# ---------- Stärke-Disziplinen ----------
notes = {("nemotron-labs-dory1.0-4b-nvfp4", 0): "Support (Vorfilter)",
         ("nemotron-labs-dory1.0-4b-nvfp4", 1): "Support (Kleinteile)",
         ("nemotron-labs-dory1.0-4b-nvfp4", 3): "Primär (Sentinel)",
         ("Muse-Glimmer-1.5-30B-Uncensored-oQ4e", 0): "Support (Sparring)",
         ("Muse-Glimmer-1.5-30B-Uncensored-oQ4e", 1): "Primär (Review)"}
g = Svg(940, "Stärke-Disziplinen — Quant Trading, Quant Coding, Quant Analyse, Agent Ops")
g.header("Disziplinen — KC-Routing", "KC-Routing, qualitativ — kein Score, kein Benchmark · Primär = erste Wahl · Support = zuarbeiten/prüfen")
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
            w = min(248, max(170, len(label) * 13 + 36))
            fs = 18 if len(label) <= 12 else 15
            g.rect(cx - w / 2, y + 24, w, 48, m["color"], rx=8)
            g.text(cx, y + 56, label.upper(), fs, C["canvas"], 700, "middle", spacing="0.5")
        else:
            w = min(248, max(170, len(label) * 12 + 36))
            fs = 17 if len(label) <= 12 else 14
            g.rect(cx - w / 2, y + 24, w, 48, C["panel2"], m["color"], rx=8)
            g.text(cx, y + 56, label.upper(), fs, m["color"], 700, "middle", spacing="0.5")
    y += 96
    g.line(48, y, 1552, y)
g.footer("TAKEAWAY  Trading bleibt Support für alle — Pricer, Risk-Engine und Trader entscheiden, kein Modell tradet.")
g.save("kc-local-ai-disciplines-2026-12.svg")

# ---------- Übersicht ----------
g = Svg(900, "KC Local AI Stack Übersicht — Roster, Rolle, Routing")
g.header("Übersicht — Roster & Routing", "Sechs Modelle, zwei Engines · Farbe = Modell · Routing qualitativ")
y = 220
for i, m in enumerate(MODELS):
    if i % 2 == 0:
        g.rect(48, y, 1504, 88, C["panel"], rx=8)
    g.model_label(72, y + 40, m)
    g.text(700, y + 52, " / ".join(m["runtimes"]), 20, C["dim"])
    g.text(980, y + 52, m["role_de"], 21)
    for k, v in enumerate(m["routing"]):
        cx = 1276 + k * 72
        if v == 2:
            g.rect(cx - 16, y + 28, 32, 32, m["color"], rx=6)
        elif v == 1:
            g.rect(cx - 16, y + 28, 32, 32, C["panel2"], m["color"], rx=6)
        else:
            g.text(cx, y + 54, "—", 20, C["muted"], 400, "middle")
    y += 96
for k, lab in enumerate(["Trading", "Coding", "Analyse", "Agent/Ops"]):
    g.text(1276 + k * 72, 208, lab, 13, C["cyan"], 700, "middle", spacing="0.5")
g.footer("TAKEAWAY  Gefüllt = Primär, Outline = Support — Trading gedeckelt, kein Modell hat Execution-Autorität.")
g.save("kc-local-ai-overview-2026-12.svg")
