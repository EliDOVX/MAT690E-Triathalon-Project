"""Fit candidate distributions to each leg's time, for the problem's data and for public race results.

Exploration only (task T10): nothing here is a modeling choice. Run from the repository root:
    python models/explore/leg_distributions/fit_legs.py
Inputs:  data/tri_results.csv, data/external/external_splits.csv
Outputs (next to this script): fits.csv, percentiles.csv, correlations.csv, field_compare.csv,
         independence_check.csv,
         fits_problem_data.png, qq_problem_data.png
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
LEGS = ["SWIM", "T1", "BIKE", "T2", "RUN", "FINALTM"]
CANDIDATES = {
    # name: (scipy distribution, fixed arguments for the fit)
    "normal": (stats.norm, {}),
    "lognormal": (stats.lognorm, {"floc": 0}),
    "gamma": (stats.gamma, {"floc": 0}),
    "weibull": (stats.weibull_min, {"floc": 0}),
    "shifted lognormal": (stats.lognorm, {}),  # 3 parameters: a minimum time plus a lognormal
}


def minutes(s):
    return pd.to_timedelta(s).dt.total_seconds() / 60


def load():
    """Return {dataset name: DataFrame of leg times in minutes}, finishers with every leg only."""
    sets = {}
    p = pd.read_csv(ROOT / "data/tri_results.csv")
    p = p.assign(**{c: minutes(p[c]) for c in LEGS})
    sets["problem data, all"] = p[LEGS]
    sets["problem data, open categories"] = p[~p.CATEGORY.str.contains("PRO|PREMIER")][LEGS]
    e = pd.read_csv(ROOT / "data/external/external_splits.csv")
    e = e[e.status == "finisher"]
    for race, g in e.groupby("race"):
        g = g.dropna(subset=["SWIM", "T1", "BIKE", "RUN"]).copy()
        for c in LEGS:
            g[c] = minutes(g[c]) if g[c].notna().all() else np.nan
        if g.T2.isna().all():  # these races report T2 inside the bike time
            g = g.rename(columns={"BIKE": "BIKE+T2"})
        sets[race] = g[[c for c in ["SWIM", "T1", "BIKE", "BIKE+T2", "T2", "RUN", "FINALTM"]
                        if c in g and g[c].notna().all()]]
    return sets


def fit_one(x, dist, fixed):
    params = dist.fit(x, **fixed)
    k = len(params) - len(fixed)
    ll = np.sum(dist.logpdf(x, *params))
    ks = stats.kstest(x, dist.cdf, args=params).statistic
    return params, 2 * k - 2 * ll, ks


def main():
    sets = load()
    fit_rows, pct_rows, corr_rows, cmp_rows = [], [], [], []
    for name, df in sets.items():
        for leg in df.columns:
            x = df[leg].to_numpy()
            emp = np.percentile(x, [5, 50, 95, 99])
            pct_rows.append({"dataset": name, "leg": leg, "n": len(x), "source": "data",
                             **dict(zip(["p5", "p50", "p95", "p99"], emp.round(2)))})
            for cname, (dist, fixed) in CANDIDATES.items():
                params, aic, ks = fit_one(x, dist, fixed)
                q = dist.ppf([0.05, 0.5, 0.95, 0.99], *params)
                pct_rows.append({"dataset": name, "leg": leg, "n": len(x), "source": cname,
                                 **dict(zip(["p5", "p50", "p95", "p99"], q.round(2)))})
                if dist is stats.lognorm:  # report as mu, sigma of log(time - shift)
                    s, loc, scale = params
                    readable = f"mu={np.log(scale):.4f} sigma={s:.4f}" + (f" shift={loc:.2f}" if "floc" not in fixed else "")
                elif dist is stats.norm:
                    readable = f"mean={params[0]:.2f} sd={params[1]:.2f}"
                elif dist is stats.gamma:
                    readable = f"shape={params[0]:.3f} scale={params[2]:.3f}"
                else:
                    readable = f"shape={params[0]:.3f} scale={params[2]:.3f}"
                fit_rows.append({"dataset": name, "leg": leg, "n": len(x), "distribution": cname,
                                 "parameters (minutes)": readable, "AIC": round(aic, 1),
                                 "KS_D": round(ks, 4),
                                 "p95_error_min": round(q[2] - emp[2], 2),
                                 "p99_error_min": round(q[3] - emp[3], 2)})
        legs = [c for c in df.columns if c != "FINALTM"]
        sp = df[legs].corr(method="spearman")
        for i, a in enumerate(legs):
            for b in legs[i + 1:]:
                corr_rows.append({"dataset": name, "leg_a": a, "leg_b": b,
                                  "spearman": round(sp.loc[a, b], 3),
                                  "pearson_of_logs": round(np.corrcoef(np.log(df[a]), np.log(df[b]))[0, 1], 3)})
        for leg in df.columns:
            x = df[leg]
            cmp_rows.append({"dataset": name, "leg": leg, "n": len(x), "median_min": round(x.median(), 2),
                             "cv": round(x.std() / x.mean(), 3),
                             "skew": round(stats.skew(x), 2),
                             "p95_over_p50": round(x.quantile(.95) / x.median(), 3)})
    fits = pd.DataFrame(fit_rows)
    fits["rank_by_AIC"] = fits.groupby(["dataset", "leg"]).AIC.rank().astype(int)
    fits.to_csv(OUT / "fits.csv", index=False)
    pd.DataFrame(pct_rows).to_csv(OUT / "percentiles.csv", index=False)
    pd.DataFrame(corr_rows).to_csv(OUT / "correlations.csv", index=False)
    pd.DataFrame(cmp_rows).to_csv(OUT / "field_compare.csv", index=False)
    independence_check(sets["problem data, all"])
    plots(sets["problem data, all"])


def independence_check(df, seed=1):
    """Total time if each leg were drawn independently (legs shuffled separately) vs. the real totals."""
    rng = np.random.default_rng(seed)
    legs = ["SWIM", "T1", "BIKE", "T2", "RUN"]
    shuffled = sum(rng.permutation(df[c].to_numpy()) for c in legs)
    rows = []
    for label, x in [("actual totals", df.FINALTM.to_numpy()), ("legs drawn independently", shuffled)]:
        q = np.percentile(x, [5, 50, 95, 99])
        rows.append({"total time": label, "sd_min": round(x.std(), 2), "p5": round(q[0], 1),
                     "p50": round(q[1], 1), "p95": round(q[2], 1), "p99": round(q[3], 1),
                     "max": round(x.max(), 1)})
    pd.DataFrame(rows).to_csv(OUT / "independence_check.csv", index=False)


def plots(df):
    fig, axes = plt.subplots(2, 3, figsize=(13, 7.5))
    fig2, axes2 = plt.subplots(2, 3, figsize=(13, 7.5))
    for ax, ax2, leg in zip(axes.flat, axes2.flat, LEGS):
        x = df[leg].to_numpy()
        ax.hist(x, bins=60, density=True, color="#cfd8e3", edgecolor="white")
        grid = np.linspace(x.min(), np.percentile(x, 99.8), 400)
        probs = (np.arange(1, len(x) + 1) - 0.5) / len(x)
        xs = np.sort(x)
        for cname, color in [("normal", "#c0504d"), ("lognormal", "#1f5fa8"), ("gamma", "#4f9a3a"),
                             ("shifted lognormal", "#8a5ab0")]:
            dist, fixed = CANDIDATES[cname]
            params = dist.fit(x, **fixed)
            ax.plot(grid, dist.pdf(grid, *params), color=color, lw=1.6, label=cname)
            ax2.plot(dist.ppf(probs, *params), xs, ".", ms=2, color=color, label=cname)
        ax.set_title(f"{leg} (n={len(x)})")
        ax.set_xlabel("minutes")
        ax2.plot([xs[0], xs[-1]], [xs[0], xs[-1]], "k--", lw=0.8)
        ax2.set_title(f"{leg}: data vs fitted quantiles")
        ax2.set_xlabel("fitted quantile (min)")
        ax2.set_ylabel("data quantile (min)")
    axes[0, 0].legend(fontsize=8)
    axes2[0, 0].legend(fontsize=8, markerscale=4)
    fig.suptitle("Problem data: leg times with fitted densities (maximum likelihood)")
    fig2.suptitle("Problem data: Q-Q plots (points on the dashed line = perfect fit)")
    fig.tight_layout()
    fig2.tight_layout()
    fig.savefig(OUT / "fits_problem_data.png", dpi=120)
    fig2.savefig(OUT / "qq_problem_data.png", dpi=120)


if __name__ == "__main__":
    main()
