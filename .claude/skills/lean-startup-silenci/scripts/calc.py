#!/usr/bin/env python3
"""Cálculos de contabilidad de la innovación para Silenci (solo biblioteca estándar).

Subcomandos:
  funnel     conversión paso a paso de un embudo
  ab-sample  tamaño de muestra por grupo para una prueba A/B de dos proporciones
  ab-test    resultado de una prueba A/B (diferencia, intervalo, p-valor)
  viral      coeficiente viral K = invitaciones por usuario x conversión
  unit       LTV, CAC, LTV/CAC y plazo de recuperación
  cohorts    tabla de retención por cohortes desde un CSV de eventos

Ejemplos:
  python3 calc.py funnel --steps "Visitas=1200,Registros=96,Reservas=11"
  python3 calc.py ab-sample --baseline 0.05 --mde 0.02
  python3 calc.py ab-test --a-n 400 --a-conv 20 --b-n 410 --b-conv 38
  python3 calc.py viral --invites 2.5 --conv 0.15 --cycle-days 14
  python3 calc.py unit --margin-month 12 --churn-month 0.08 --cac 40
  python3 calc.py cohorts --csv eventos.csv --period week
"""
import argparse
import csv
import math
import sys
from collections import defaultdict
from datetime import date, datetime
from statistics import NormalDist

N = NormalDist()


def pct(x):
    return f"{100 * x:.1f}%"


def cmd_funnel(a):
    steps = []
    for part in a.steps.split(","):
        name, _, val = part.partition("=")
        steps.append((name.strip(), float(val)))
    if len(steps) < 2:
        sys.exit("Hacen falta al menos dos pasos: --steps 'A=100,B=20'")
    print("| Paso | Cantidad | Conversión desde el paso anterior | Conversión desde el inicio |")
    print("|---|---|---|---|")
    first = steps[0][1]
    prev = None
    for name, v in steps:
        c_prev = "-" if prev is None else (pct(v / prev) if prev else "n/d")
        c_first = pct(v / first) if first else "n/d"
        print(f"| {name} | {v:g} | {c_prev} | {c_first} |")
        prev = v
    worst = min(((steps[i][0], steps[i + 1][0], steps[i + 1][1] / steps[i][1])
                 for i in range(len(steps) - 1) if steps[i][1]), key=lambda t: t[2], default=None)
    if worst:
        print(f"\nMayor fuga: {worst[0]} -> {worst[1]} ({pct(worst[2])}).")


def cmd_ab_sample(a):
    p1 = a.baseline
    p2 = p1 + a.mde if not a.relative else p1 * (1 + a.mde)
    if not (0 < p1 < 1 and 0 < p2 < 1):
        sys.exit("Las proporciones deben estar entre 0 y 1.")
    za = N.inv_cdf(1 - a.alpha / 2)
    zb = N.inv_cdf(a.power)
    pbar = (p1 + p2) / 2
    n = ((za * math.sqrt(2 * pbar * (1 - pbar)) + zb * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2) / (p1 - p2) ** 2
    n = math.ceil(n)
    print(f"Base {pct(p1)} -> objetivo {pct(p2)} (alfa {a.alpha}, potencia {a.power}).")
    print(f"Tamaño de muestra: {n} por grupo ({2 * n} en total).")
    if n > 2000:
        print("Aviso: requiere mucho volumen; con poco tráfico considera un cambio mayor, una prueba cualitativa o una comparación antes/después (indicio, no prueba).")


def cmd_ab_test(a):
    n1, c1, n2, c2 = a.a_n, a.a_conv, a.b_n, a.b_conv
    p1, p2 = c1 / n1, c2 / n2
    pp = (c1 + c2) / (n1 + n2)
    se0 = math.sqrt(pp * (1 - pp) * (1 / n1 + 1 / n2))
    z = (p2 - p1) / se0 if se0 else 0.0
    pval = 2 * (1 - N.cdf(abs(z)))
    se = math.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    zc = N.inv_cdf(1 - a.alpha / 2)
    lo, hi = (p2 - p1) - zc * se, (p2 - p1) + zc * se
    print(f"A: {c1}/{n1} = {pct(p1)}   B: {c2}/{n2} = {pct(p2)}")
    print(f"Diferencia B-A: {100 * (p2 - p1):+.2f} puntos (IC {100 * (1 - a.alpha):.0f}%: {100 * lo:+.2f} a {100 * hi:+.2f})")
    print(f"z = {z:.2f}, p = {pval:.4f}  ->  {'diferencia estadísticamente significativa' if pval < a.alpha else 'sin evidencia suficiente de diferencia'}")
    if min(c1, c2) < 30 or min(n1, n2) < 100:
        print("Aviso: muy pocas conversiones o muestra pequeña; trátalo como indicio, no como prueba.")


def cmd_viral(a):
    k = a.invites * a.conv
    print(f"K = {a.invites:g} x {a.conv:g} = {k:.2f}")
    if k >= 1:
        print("K >= 1: cada usuario trae al menos otro; el crecimiento puede sostenerse por sí solo (si se mantiene al escalar).")
    else:
        print(f"K < 1: el boca a boca amplifica pero no basta. Cada 100 usuarios iniciales acaban siendo ~{100 / (1 - k):.0f} en total.")
    if a.cycle_days:
        print(f"Ciclo de {a.cycle_days:g} días: cuanto más corto es el ciclo, más rápido se acumula el efecto viral.")


def cmd_unit(a):
    ltv = a.margin_month / a.churn_month
    ratio = ltv / a.cac
    payback = a.cac / a.margin_month
    print(f"Vida media estimada: {1 / a.churn_month:.1f} meses")
    print(f"LTV = {a.margin_month:g} / {a.churn_month:g} = {ltv:.2f}")
    print(f"LTV/CAC = {ratio:.2f}   Recuperación del CAC: {payback:.1f} meses")
    print("Son estimaciones; con pocos datos el abandono y el margen son inciertos. Repite con cohortes reales.")


def parse_date(s):
    s = s.strip()
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M:%S"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            pass
    raise ValueError(f"Fecha no reconocida: {s!r}")


def cmd_cohorts(a):
    days = 7 if a.period == "week" else 30
    users = defaultdict(set)      # (cohort, idx) -> usuarios activos
    size = defaultdict(set)       # cohort -> usuarios
    signup = {}
    rows = []
    with open(a.csv, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            u = r[a.user_col]
            s = parse_date(r[a.signup_col])
            e = parse_date(r[a.event_col])
            signup[u] = min(s, signup.get(u, s))
            rows.append((u, e))
    for u, s in signup.items():
        size[(s - date(2000, 1, 3)).days // days].add(u)  # 2000-01-03 es lunes
    for u, e in rows:
        s = signup[u]
        idx = (e - s).days // days
        if idx < 0 or idx > a.max_periods:
            continue
        users[((s - date(2000, 1, 3)).days // days, idx)].add(u)
    cohorts = sorted(size)
    unit = "semana" if a.period == "week" else "mes"
    print(f"Retención por cohorte (columnas = {unit}s desde el registro; celdas = % de la cohorte activa)\n")
    head = "| Cohorte (inicio) | Usuarios | " + " | ".join(f"{unit[0].upper()}{i}" for i in range(a.max_periods + 1)) + " |"
    print(head)
    print("|" + "---|" * (a.max_periods + 3))
    for c in cohorts:
        start = date(2000, 1, 3).toordinal() + c * days
        n = len(size[c])
        cells = []
        for i in range(a.max_periods + 1):
            cells.append(pct(len(users[(c, i)]) / n) if n else "-")
        print(f"| {date.fromordinal(start).isoformat()} | {n} | " + " | ".join(cells) + " |")
    if any(len(size[c]) < 20 for c in cohorts):
        print("\nAviso: hay cohortes con menos de 20 usuarios; las diferencias entre filas pueden ser azar.")


def main():
    p = argparse.ArgumentParser(description="Cálculos de contabilidad de la innovación para Silenci")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("funnel"); s.add_argument("--steps", required=True, help="'Paso=cantidad,Paso=cantidad,...'"); s.set_defaults(f=cmd_funnel)

    s = sub.add_parser("ab-sample")
    s.add_argument("--baseline", type=float, required=True, help="conversión actual, p. ej. 0.05")
    s.add_argument("--mde", type=float, required=True, help="mejora mínima a detectar (absoluta, p. ej. 0.02)")
    s.add_argument("--relative", action="store_true", help="interpretar --mde como mejora relativa (0.2 = +20%)")
    s.add_argument("--alpha", type=float, default=0.05); s.add_argument("--power", type=float, default=0.8)
    s.set_defaults(f=cmd_ab_sample)

    s = sub.add_parser("ab-test")
    for k in ("a-n", "a-conv", "b-n", "b-conv"):
        s.add_argument("--" + k, type=int, required=True)
    s.add_argument("--alpha", type=float, default=0.05); s.set_defaults(f=cmd_ab_test)

    s = sub.add_parser("viral")
    s.add_argument("--invites", type=float, required=True, help="invitaciones enviadas por usuario")
    s.add_argument("--conv", type=float, required=True, help="proporción de invitaciones que se convierte")
    s.add_argument("--cycle-days", type=float); s.set_defaults(f=cmd_viral)

    s = sub.add_parser("unit")
    s.add_argument("--margin-month", type=float, required=True, help="margen de contribución mensual por cliente")
    s.add_argument("--churn-month", type=float, required=True, help="abandono mensual, p. ej. 0.08")
    s.add_argument("--cac", type=float, required=True); s.set_defaults(f=cmd_unit)

    s = sub.add_parser("cohorts")
    s.add_argument("--csv", required=True)
    s.add_argument("--user-col", default="user_id"); s.add_argument("--signup-col", default="signup_date")
    s.add_argument("--event-col", default="event_date")
    s.add_argument("--period", choices=["week", "month"], default="week")
    s.add_argument("--max-periods", type=int, default=8); s.set_defaults(f=cmd_cohorts)

    a = p.parse_args()
    try:
        a.f(a)
    except (ValueError, KeyError, ZeroDivisionError, FileNotFoundError) as e:
        sys.exit(f"Error: {e}")


if __name__ == "__main__":
    main()
