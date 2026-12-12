import sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats


def main(clean_csv, out):
    d = pd.read_csv(clean_csv)
    d = d[d.age == 28]
    fit = pd.read_csv(f"{out}/fit.csv").set_index("model")
    a, b = fit.loc["linear", ["p1", "p2"]]
    A, k = fit.loc["exponential", ["p1", "p2"]]

    x = np.linspace(d.wc.min(), d.wc.max(), 200)
    plt.figure(figsize=(4, 3))
    plt.scatter(d.wc, d.strength, s=8, alpha=0.6, label="data (28 d)")
    plt.plot(x, a + b * x, label="linear")
    plt.plot(x, A * np.exp(-k * x), label="exponential")
    plt.xlabel("water/cement ratio"); plt.ylabel("strength (MPa)"); plt.legend()
    plt.tight_layout(); plt.savefig(f"{out}/fig_wc.png", dpi=200); plt.close()

    r = pd.read_csv(f"{out}/residuals.csv").residual
    plt.figure(figsize=(3.5, 3))
    stats.probplot(r, dist="norm", plot=plt)
    plt.title("Q-Q plot of residuals")
    plt.tight_layout(); plt.savefig(f"{out}/fig_qq.png", dpi=200); plt.close()


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
