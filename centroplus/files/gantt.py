"""Genera Gantt.png (release plan CentroPlus, baseline 29/01/2027). Uso: python3 gantt.py (richiede matplotlib)."""
from datetime import date, timedelta
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.ticker
import matplotlib.pyplot as plt

D = lambda s: date.fromisoformat(s)
GEST, DEV, REL, PRIV, MS = "#8a8a8a", "#2563eb", "#16a34a", "#ea580c", "#111827"

# (etichetta, inizio, fine inclusa, colore, è_milestone, è_riepilogo)
righe = [
    ("1. Gestione di progetto", "2027-01-04", "2027-07-30", GEST, False, True),
    ("   Scoping", "2027-01-04", "2027-01-15", GEST, False, False),
    ("   Planning", "2027-01-18", "2027-01-29", GEST, False, False),
    ("   M0 – Piano approvato", "2027-01-29", None, MS, True, False),
    ("2. Sprint 0 – Fondamenta", "2027-02-01", "2027-02-05", DEV, False, False),
    ("3. Release 1 – MVP Cesena", "2027-02-08", "2027-04-02", DEV, False, True),
    ("   Sprint 1–4", "2027-02-08", "2027-04-02", DEV, False, False),
    ("   UAT, formazione, go-live Cesena", "2027-03-29", "2027-04-02", REL, False, False),
    ("   M2 – R1 in esercizio", "2027-04-02", None, MS, True, False),
    ("4. Release 2 – Campi e accesso", "2027-04-05", "2027-05-28", DEV, False, True),
    ("   Sprint 5–8", "2027-04-05", "2027-05-28", DEV, False, False),
    ("   Test di carico", "2027-05-17", "2027-05-21", REL, False, False),
    ("   UAT, formazione, go-live Forlì", "2027-05-24", "2027-05-28", REL, False, False),
    ("   M3 – R2 in esercizio", "2027-05-28", None, MS, True, False),
    ("5. Release 3 – Servizi e pagamenti", "2027-05-31", "2027-07-23", DEV, False, True),
    ("   Sprint 9–12", "2027-05-31", "2027-07-23", DEV, False, False),
    ("   UAT, formazione, go-live Rimini", "2027-07-19", "2027-07-23", REL, False, False),
    ("   M4 – R3 in esercizio", "2027-07-23", None, MS, True, False),
    ("6. Privacy e sicurezza", "2027-02-01", "2027-05-21", PRIV, False, True),
    ("   DPIA certificato medico", "2027-02-01", "2027-03-19", PRIV, False, False),
    ("   M1 – DPIA approvata", "2027-03-19", None, MS, True, False),
    ("   Penetration test", "2027-05-10", "2027-05-21", PRIV, False, False),
    ("7. Chiusura", "2027-07-26", "2027-07-30", GEST, False, False),
    ("   M5 – Progetto chiuso", "2027-07-30", None, MS, True, False),
]
sprint = [("S0", "2027-02-01", 1)] + [(f"S{i}", (D("2027-02-08") + timedelta(weeks=2 * (i - 1))).isoformat(), 2) for i in range(1, 13)]

fig, ax = plt.subplots(figsize=(13, 8.5))
n = len(righe)
for k, (lab, s, e, col, ms, summ) in enumerate(righe):
    y = n - 1 - k
    if ms:
        ax.plot(mdates.date2num(D(s)), y, marker="D", ms=9, color=col, zorder=3)
        ax.text(mdates.date2num(D(s)) + 2, y, D(s).strftime("%d/%m"), va="center", fontsize=8, color=col)
        continue
    x0, x1 = mdates.date2num(D(s)), mdates.date2num(D(e) + timedelta(days=1))
    h = 0.35 if summ else 0.6
    ax.barh(y, x1 - x0, left=x0, height=h, color=col, alpha=0.45 if summ else 0.9, edgecolor=col)

for nome, s, w in sprint:  # fasce degli sprint
    x0 = mdates.date2num(D(s))
    ax.axvspan(x0, x0 + 7 * w - 2, color="#e5e7eb", alpha=0.35 if int(nome[1:]) % 2 == 0 else 0.0, zorder=0)
    ax.text(x0 + (7 * w - 2) / 2, n - 0.2, nome, ha="center", fontsize=7, color="#6b7280")
for fest in ["2027-01-06", "2027-03-29", "2027-06-02"]:
    ax.axvline(mdates.date2num(D(fest)), color="#dc2626", lw=0.8, ls=":")

ax.set_yticks(range(n))
ax.set_yticklabels([r[0] for r in reversed(righe)], fontsize=9)
for lbl, r in zip(ax.get_yticklabels(), reversed(righe)):
    if r[5] or not r[0].startswith("   "):
        lbl.set_fontweight("bold")
ax.set_ylim(-0.7, n + 0.2)
ax.xaxis_date()
ax.xaxis.set_major_locator(mdates.MonthLocator())
MESI = ["gen", "feb", "mar", "apr", "mag", "giu", "lug", "ago", "set", "ott", "nov", "dic"]
ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{MESI[mdates.num2date(v).month - 1]} {mdates.num2date(v).year}"))
ax.set_xlim(mdates.date2num(D("2027-01-01")), mdates.date2num(D("2027-08-04")))
ax.grid(axis="x", color="#d1d5db", lw=0.6)
for sp in ("top", "right"):
    ax.spines[sp].set_visible(False)
ax.set_title("CentroPlus – Gantt di progetto (baseline approvata il 29/01/2027)", loc="left", fontweight="bold", fontsize=12)
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
ax.legend(handles=[Patch(color=GEST, label="Gestione"), Patch(color=DEV, label="Sviluppo (sprint)"),
                   Patch(color=REL, label="Rilasci in sede / test"), Patch(color=PRIV, label="Privacy e sicurezza"),
                   Line2D([], [], marker="D", ls="", color=MS, label="Milestone"),
                   Line2D([], [], ls=":", color="#dc2626", label="Festività")],
          loc="lower left", fontsize=8, frameon=False, ncol=3)
fig.tight_layout()
out = Path(__file__).resolve().parent / "Gantt.png"
fig.savefig(out, dpi=160)
print("Salvato", out)
