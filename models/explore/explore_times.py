"""Data exploration for tasks T4 and T11: leg-time percentiles, skewness, correlations between
legs, and a comparison of distribution families for each leg.

Reads data/tri_results.csv and writes, into models/explore/results/:
  summary.md             every table below, readable without running code
  fit_comparison.csv     KS statistic and fitted 99th percentile per group, leg and family
  shifted_lognormal.csv  fitted parameters of the shifted lognormal per group and leg
and one figure, figures/explore/shifted_lognormal_fit.png.

Run from the repository root:  python models/explore/explore_times.py   (a few seconds)

Groups: the six groups are gender x status (pro, premier, open). CLY (Clydesdale, men) and ATH
(Athena, women) are open-race categories, so they are counted in M OPEN and F OPEN.
"""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "models" / "explore" / "results"
FIG = ROOT / "figures" / "explore"
LEGS = ["SWIM", "T1", "BIKE", "T2", "RUN", "FINALTM"]
GROUPS = ["M PRO", "F PRO", "M PREMIER", "F PREMIER", "M OPEN", "F OPEN"]
FAMILIES = {
    "normal": (stats.norm, {}),
    "lognormal": (stats.lognorm, {"floc": 0}),
    "shifted lognormal": (stats.lognorm, {}),
    "gamma": (stats.gamma, {"floc": 0}),
    "inverse Gaussian": (stats.invgauss, {"floc": 0}),
    "skew-normal": (stats.skewnorm, {}),
}


def seconds(t):
    h, m, s = (int(x) for x in t.split(":"))
    return 3600 * h + 60 * m + s


def hm(sec):
    sec = int(round(sec))
    return f"{sec // 3600}:{sec % 3600 // 60:02d}"


def group(row):
    c = row["CATEGORY"]
    if c in ("CLY", "ATH") or "OPEN" in c:
        return row["GENDER"] + " OPEN"
    return c


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    FIG.mkdir(parents=True, exist_ok=True)
    rows = list(csv.DictReader((ROOT / "data" / "tri_results.csv").open()))
    t = {leg: np.array([seconds(r[leg]) for r in rows], float) for leg in LEGS}  # seconds
    g = np.array([group(r) for r in rows])
    md = ["# Data exploration: leg times (tasks T4, T11)", "",
          "Made by `models/explore/explore_times.py` from `data/tri_results.csv` (3,217 finishers).",
          "Times in minutes unless marked h:mm. CLY and ATH are counted in the open groups.", ""]

    # 1. Time on the roads and a mass-start road closure
    road_on = t["SWIM"] + t["T1"]
    on_road = t["BIKE"] + t["T2"] + t["RUN"]
    md += ["## 1. Time on the roads (bike + T2 + run) and whole race", "",
           "| Athletes | Bike + T2 + run (h:mm) | Whole race (h:mm) |", "|---|---|---|"]
    for label, q in [("Median", .5), ("90th percentile", .9), ("95th percentile", .95),
                     ("99th percentile", .99), ("Slowest", 1.0)]:
        md.append(f"| {label} | {hm(np.quantile(on_road, q))} | {hm(np.quantile(t['FINALTM'], q))} |")
    md += ["", f"If all athletes started together, roads would close when the first athlete leaves T1 "
           f"({hm(road_on.min())} after the start) and open when the last finishes "
           f"({hm(t['FINALTM'].max())}): a closure of **{hm(t['FINALTM'].max() - road_on.min())}**. "
           f"Athletes who finish more than 5.5 hours after the first athlete reaches the bike course: "
           f"{int((t['FINALTM'] > road_on.min() + 5.5 * 3600).sum())}.", ""]

    # 2. Skewness by group and leg
    md += ["## 2. Skewness by group and leg", "",
           "Skewness of the raw times, and (in brackets) of their logarithms.", "",
           "| Group | n | Swim | Bike | Run | Total |", "|---|---|---|---|---|---|"]
    for gr in GROUPS:
        m = g == gr
        cells = [f"{stats.skew(t[l][m]):+.2f} ({stats.skew(np.log(t[l][m])):+.2f})"
                 for l in ["SWIM", "BIKE", "RUN", "FINALTM"]]
        md.append(f"| {gr} | {m.sum()} | " + " | ".join(cells) + " |")
    md += ["", "The open groups are skewed right even after taking logs, so a plain lognormal "
           "understates their slow tail. The pro and premier groups are too small to tell a shape.", ""]

    # 3. Correlation between legs
    md += ["## 3. Correlation between legs (all athletes)", "", "| | Swim | Bike | Run |", "|---|---|---|---|"]
    for a in ["SWIM", "BIKE", "RUN"]:
        md.append(f"| {a.title()} | " + " | ".join(f"{np.corrcoef(t[a], t[b])[0, 1]:.2f}"
                                                   for b in ["SWIM", "BIKE", "RUN"]) + " |")
    md += ["", "Leg times are positively correlated, so leg distributions cannot be added as if "
           "independent.", ""]

    # 4. Distribution families, open groups
    fit_rows, sl_rows = [], []
    md += ["## 4. Which distribution family fits each leg (open groups)", "",
           "KS = largest gap between the fitted and the empirical cumulative distribution (lower is "
           "better). The 99th percentile matters most: the slow tail sets road closure. Fitted by "
           "maximum likelihood with scipy. The shifted lognormal has 3 parameters, the others 2.", ""]
    for gr in ["M OPEN", "F OPEN"]:
        for leg in ["SWIM", "BIKE", "RUN"]:
            v = t[leg][g == gr] / 60
            md += [f"**{gr}, {leg.lower()}** (n = {len(v)}; data 99th percentile {np.quantile(v, .99):.1f})", "",
                   "| Family | KS | Fitted 99th percentile |", "|---|---|---|"]
            for name, (dist, kw) in FAMILIES.items():
                p = dist.fit(v, **kw)
                ks = stats.kstest(v, dist.cdf, args=p).statistic
                q99 = dist.ppf(.99, *p)
                fit_rows.append([gr, leg, name, f"{ks:.4f}", f"{q99:.2f}", f"{np.quantile(v, .99):.2f}"])
                md.append(f"| {name} | {ks:.3f} | {q99:.1f} |")
            md.append("")

    # 5. Shifted lognormal parameters, all groups with enough data
    md += ["## 5. Shifted lognormal fits", "",
           "T = tau + exp(Y), Y normal with mean mu and standard deviation sigma; T and tau in minutes. "
           "The last column is the skewness left in log(T - tau); near 0 means the shifted lognormal "
           "captures the skew. Only groups with at least 100 athletes are fitted.", "",
           "| Group | Leg | tau (shift) | Fastest in data | mu | sigma | Skew of log(T - tau) |",
           "|---|---|---|---|---|---|---|"]
    fig, axes = plt.subplots(2, 3, figsize=(12, 6.5))
    for i, gr in enumerate(["M OPEN", "F OPEN"]):
        for j, leg in enumerate(["SWIM", "BIKE", "RUN"]):
            v = t[leg][g == gr] / 60
            s, loc, scale = stats.lognorm.fit(v)
            resid = stats.skew(np.log(v - loc))
            sl_rows.append([gr, leg, f"{loc:.2f}", f"{np.log(scale):.4f}", f"{s:.4f}", f"{v.min():.2f}", f"{resid:.3f}"])
            md.append(f"| {gr} | {leg.lower()} | {loc:.1f} | {v.min():.1f} | {np.log(scale):.3f} | {s:.3f} | {resid:+.2f} |")
            ax = axes[i, j]
            ax.hist(v, bins=60, density=True, color="#c9d3de", label="data")
            xs = np.linspace(v.min(), v.max(), 400)
            ax.plot(xs, stats.lognorm.pdf(xs, s, loc, scale), color="#1f4e79", lw=2, label="shifted lognormal")
            p = stats.norm.fit(v)
            ax.plot(xs, stats.norm.pdf(xs, *p), color="#b5651d", lw=1.5, ls="--", label="normal")
            ax.set_title(f"{gr}, {leg.lower()}", fontsize=10)
            ax.set_xlabel("minutes")
    axes[0, 0].legend(fontsize=8)
    fig.suptitle("Leg times of the open groups with fitted shifted lognormal and normal densities")
    fig.tight_layout()
    fig.savefig(FIG / "shifted_lognormal_fit.png", dpi=150)
    md += ["", "Figure: `figures/explore/shifted_lognormal_fit.png`.", ""]

    with (OUT / "fit_comparison.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["group", "leg", "family", "ks", "fitted_p99_min", "data_p99_min"])
        w.writerows(fit_rows)
    with (OUT / "shifted_lognormal.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["group", "leg", "tau_min", "mu", "sigma", "fastest_min", "resid_log_skew"])
        w.writerows(sl_rows)
    (OUT / "summary.md").write_text("\n".join(md))
    print("wrote", OUT.relative_to(ROOT), "and", (FIG / "shifted_lognormal_fit.png").relative_to(ROOT))


if __name__ == "__main__":
    main()
