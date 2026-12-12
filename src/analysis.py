import sys
import numpy as np
import pandas as pd
from scipy import stats
from scipy.optimize import curve_fit



def line(x, a, b):
    return a + b * x


def expo(x, A, k):

    return A * np.exp(-k * x)


def r2(y, pred):
    return 1 - np.sum((y - pred) ** 2) / np.sum((y - y.mean()) ** 2)


def main(clean_csv, out):
    df = pd.read_csv(clean_csv)
    d = df[df.age == 28]
    print(f"28-day samples used: {len(d)} of {len(df)}")
    x, y = d.wc.values, d.strength.values

    rows, resid = [], {}
    for name, f, p0 in (("linear", line, [60, -50]), ("exponential", expo, [100, 1.0])):
        p, cov = curve_fit(f, x, y, p0=p0, maxfev=10000)
        e = np.sqrt(np.diag(cov))
        pred = f(x, *p)
        rows.append((name, p[0], e[0], p[1], e[1], r2(y, pred),
                     np.sqrt(np.mean((y - pred) ** 2))))
        resid[name] = y - pred
    pd.DataFrame(rows, columns=["model", "p1", "e1", "p2", "e2", "R2", "RMSE"]) \
        .to_csv(f"{out}/fit.csv", index=False)
    

    rho, p_rho = stats.spearmanr(x, y)
    W, p_sw = stats.shapiro(resid["exponential"])
    low, high = y[x <= np.median(x)], y[x > np.median(x)]
    U, p_mw = stats.mannwhitneyu(low, high, alternative="two-sided")
    pd.DataFrame([("Spearman rho (wc vs strength)", rho, p_rho),
                  ("Shapiro-Wilk (exp. residuals)", W, p_sw),
                  ("Mann-Whitney low vs high wc", U, p_mw)],
                 columns=["test", "statistic", "p"]).to_csv(f"{out}/tests.csv", index=False)
    pd.DataFrame({"residual": resid["exponential"]}).to_csv(f"{out}/residuals.csv", index=False)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
