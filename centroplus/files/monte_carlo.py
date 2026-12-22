"""Previsione Monte Carlo per il release plan di CentroPlus.

Modello:
- velocita' media del team incerta: triangolare (min 16, moda 22, max 28) SP/sprint
- variabilita' di ogni sprint: +/-20% intorno alla media
- primo sprint al 80% (rodaggio)
- crescita opzionale dello scope (uniforme tra 0 e `growth`)

Uso: python3 monte_carlo.py
"""
import random

N = 20_000


def probabilita(target_sp, sprint, growth=0.0, seed=7):
    rnd = random.Random(seed)
    ok = 0
    for _ in range(N):
        media = rnd.triangular(16, 28, 22)
        obiettivo = target_sp * (1 + rnd.uniform(0, growth))
        fatto = 0.0
        for s in range(1, sprint + 1):
            v = media * rnd.uniform(0.8, 1.2)
            if s == 1:
                v *= 0.8
            fatto += v
        ok += fatto >= obiettivo
    return ok / N * 100


if __name__ == "__main__":
    scenari = [
        ("R1 scope iniziale (86 SP) entro S4", 86, 4, 0.0),
        ("R1 scope ridotto (71 SP) entro S4", 71, 4, 0.0),
        ("Tutti i Must (148 SP) entro S8", 148, 8, 0.0),
        ("Must + Should (196 SP) entro S12", 196, 12, 0.0),
        ("Tutto il backlog (214 SP) entro S12", 214, 12, 0.0),
        ("Tutto il backlog +20% scope entro S12", 214, 12, 0.2),
        ("Must + Should +20% scope entro S12", 196, 12, 0.2),
    ]
    for nome, sp, sprint, g in scenari:
        print(f"{nome:45s} {probabilita(sp, sprint, g):5.1f}%")
