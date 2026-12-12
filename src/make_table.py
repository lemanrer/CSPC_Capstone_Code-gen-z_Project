import sys
import pandas as pd


def main(out):
    fit = pd.read_csv(f"{out}/fit.csv")
    L = [r"\begin{tabular}{@{}lrrrr@{}}", r"\toprule",
         r"Model & $p_1$ & $p_2$ & $R^2$ & RMSE \\", r"\midrule"]
    for _, r in fit.iterrows():
        L.append(f"{r['model']} & ${r['p1']:.2f}\\pm{r['e1']:.2f}$ & "
                 f"${r['p2']:.2f}\\pm{r['e2']:.2f}$ & {r['R2']:.3f} & {r['RMSE']:.2f} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    open(f"{out}/table_fit.tex", "w").write("\n".join(L))

    t = pd.read_csv(f"{out}/tests.csv")
    L = [r"\begin{tabular}{@{}p{4.4cm}rr@{}}", r"\toprule",
         r"Test & Statistic & $p$-value \\", r"\midrule"]
    for _, r in t.iterrows():
        L.append(f"{r['test']} & {r['statistic']:.3f} & {r['p']:.2e} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    open(f"{out}/table_tests.tex", "w").write("\n".join(L))


if __name__ == "__main__":
    main(sys.argv[1])
