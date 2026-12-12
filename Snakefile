rule all:
    input:
        "results/fig_wc.png", "results/fig_qq.png",
        "results/table_fit.tex", "results/table_tests.tex"

rule clean:
    input: "data/Concrete_Data.csv"
    output: "data/clean.csv"
    shell: "python src/clean.py {input} {output}"

rule analyse:
    input: "data/clean.csv"
    output: "results/fit.csv", "results/tests.csv", "results/residuals.csv"
    shell: "python src/analysis.py {input} results"

rule plots:
    input: "data/clean.csv", "results/fit.csv", "results/residuals.csv"
    output: "results/fig_wc.png", "results/fig_qq.png"
    shell: "python src/plots.py {input[0]} results"

rule tables:
    input: "results/fit.csv", "results/tests.csv"
    output: "results/table_fit.tex", "results/table_tests.tex"
    shell: "python src/make_table.py results"
