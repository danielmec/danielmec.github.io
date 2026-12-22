"""Genera i grafici di monitoraggio di CentroPlus (burnup, velocity, Earned Value).

Uso: python3 grafici.py   (richiede matplotlib). I PNG vengono salvati nella cartella dello script.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent
SPRINT = [f"S{i}" for i in range(1, 13)]
X = list(range(1, 13))

# --- Dati di progetto ---------------------------------------------------------
pianificati = [20, 21, 22, 14, 23, 24, 22, 22, 20, 20, 20, 18]   # SP impegnati in sprint planning
completati = [17, 21, 22, 14, 23, 24, 19, 22, 14, 18, 17, 14]    # SP completati (DoD)
scope = [214, 214, 217, 217, 217, 222, 225, 225, 233, 225, 225, 225]
piano = [71 * i / 4 for i in range(1, 5)] + [71 + 77 * i / 4 for i in range(1, 5)] + [148 + 66 * i / 4 for i in range(1, 5)]

giorni = [10, 10, 10, 9, 10, 10, 10, 10, 9, 10, 10, 10]
costo_giorno = 923.8
extra = [0, 0, 0, 356, 0, 0, 0, 0, 356, 968, 764, 356]           # giorni extra tester/UX (EUR)


def cumulata(valori):
    tot, out = 0, []
    for v in valori:
        tot += v
        out.append(tot)
    return out


fatti_cum = cumulata(completati)
pv = cumulata([g * costo_giorno for g in giorni])
ac = cumulata([g * costo_giorno + e for g, e in zip(giorni, extra)])
bac = pv[-1]
ev = [bac * f / s for f, s in zip(fatti_cum, scope)]

plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
BLU, ARANCIO, GRIGIO, VERDE = "#2563eb", "#ea580c", "#6b7280", "#16a34a"

# --- 1. Release burnup ---------------------------------------------------------
fig, ax = plt.subplots(figsize=(8, 4.2))
ax.step(X, scope, where="mid", color=ARANCIO, lw=2, label="Scope totale (SP)")
ax.plot(X, piano, color=GRIGIO, ls="--", lw=1.5, label="Piano (release plan)")
ax.plot(X, fatti_cum, color=BLU, lw=2.5, marker="o", label="Completati (cumulato)")
for x, lbl in [(4, "R1"), (8, "R2"), (12, "R3")]:
    ax.axvline(x, color=GRIGIO, lw=0.6, alpha=0.5)
    ax.text(x, 5, lbl, ha="center", color=GRIGIO)
ax.annotate("CR-01 +3", (3, 217), (1.6, 232), arrowprops=dict(arrowstyle="->", color=ARANCIO), color=ARANCIO)
ax.annotate("M-03 +8", (9, 233), (7.6, 245), arrowprops=dict(arrowstyle="->", color=ARANCIO), color=ARANCIO)
ax.annotate("M-04 −8", (10, 225), (10.4, 245), arrowprops=dict(arrowstyle="->", color=ARANCIO), color=ARANCIO)
ax.set_xticks(X, SPRINT)
ax.set_ylim(0, 255)
ax.set_ylabel("Story point")
ax.set_title("Release burnup – CentroPlus", loc="left", fontweight="bold")
ax.legend(loc="lower right", frameon=False)
fig.tight_layout()
fig.savefig(OUT / "burnup.png", dpi=160)

# --- 2. Velocity ---------------------------------------------------------------
fig, ax = plt.subplots(figsize=(8, 3.8))
w = 0.38
ax.bar([x - w / 2 for x in X], pianificati, w, color="#bfdbfe", label="Impegnati")
ax.bar([x + w / 2 for x in X], completati, w, color=BLU, label="Completati")
ax.axhline(22, color=ARANCIO, ls="--", lw=1.2, label="Velocity stimata (22)")
ax.set_xticks(X, SPRINT)
ax.set_ylabel("Story point")
ax.set_title("Velocity per sprint", loc="left", fontweight="bold")
ax.legend(frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(0.5, -0.1))
fig.tight_layout()
fig.savefig(OUT / "velocity.png", dpi=160)

# --- 3. Earned Value -----------------------------------------------------------
fig, ax = plt.subplots(figsize=(8, 4.2))
ax.plot(X, [v / 1000 for v in pv], color=GRIGIO, ls="--", lw=1.8, label="PV – valore pianificato")
ax.plot(X, [v / 1000 for v in ev], color=VERDE, lw=2.5, marker="o", label="EV – valore guadagnato")
ax.plot(X, [v / 1000 for v in ac], color=ARANCIO, lw=2, marker="s", ms=4, label="AC – costo reale")
ax.set_xticks(X, SPRINT)
ax.set_ylabel("k€ (cumulato)")
ax.set_title("Earned Value – fase di sviluppo (BAC 109 k€)", loc="left", fontweight="bold")
ax.legend(frameon=False, loc="upper left")
fig.tight_layout()
fig.savefig(OUT / "earned_value.png", dpi=160)

print("Grafici salvati in", OUT)
