# Concrete Compressive Strength Analysis

## About the Project :)

This project explores how the water-to-cement (w/c) ratio affects the compressive strength of concrete. The main goal is to analyse the relationship between these two variables and see how well different mathematical models can describe it.

We use Python to clean and analyse the dataset, fit linear and exponential models, perform statistical tests, and create visualisations to better understand the results.

The analysis focuses specifically on concrete samples with a curing age of **28 days**.

## What Does the Project Do? :)

The project follows a few main steps:

1. **Data Cleaning:** The original dataset is processed by removing missing values, duplicate rows, and invalid observations. A new column representing the water-to-cement ratio is also calculated.

2. **Data Analysis:** We select the samples cured for 28 days and examine the relationship between their water-to-cement ratio and compressive strength.

3. **Model Fitting:** Two mathematical models are used to describe this relationship:
   - Linear model: \(y = a + bx\)
   - Exponential model: \(y = Ae^{-kx}\)

   Their performance is evaluated using R² and RMSE.

4. **Statistical Tests:** Three statistical tests are performed:
   - Spearman correlation to examine the relationship between the two variables.
   - Shapiro-Wilk test to check the normality of the exponential model's residuals.
   - Mann-Whitney U test to compare concrete strength between samples with lower and higher water-to-cement ratios.

5. **Visualisation:** Graphs are generated to compare the fitted models with the experimental data and to examine the residual distribution.

6. **Results:** The analysis produces CSV files, plots, and LaTeX tables containing the calculated results.

## Project Structure :)

```text
CSPC_Capstone_Code-gen-z_Project/
|
|-- data/
|   |-- Concrete_Data.csv
|   +-- clean.csv
|
|-- src/
|   |-- common.py
|   |-- clean.py
|   |-- analysis.py
|   |-- plots.py
|   +-- make_table.py
|
|-- tests/
|   +-- test_all.py
|
|-- results/
|   |-- fit.csv
|   |-- tests.csv
|   |-- residuals.csv
|   |-- fig_wc.png
|   |-- fig_qq.png
|   |-- table_fit.tex
|   +-- table_tests.tex
|
|-- Snakefile
|-- environment.yml
|-- LICENSE
+-- README.md
```

## Technologies Used :)

- **Python 3.11** – Main programming language.
- **Pandas** – Data loading, cleaning, and manipulation.
- **NumPy** – Numerical calculations.
- **SciPy** – Curve fitting and statistical tests.
- **Matplotlib** – Data visualisation.
- **Snakemake** – Automating and managing the analysis workflow.
- **Pytest** – Testing the main functions of the project.

## Installation :)

We recommend using Conda to create the required environment.

First, clone the repository:

```bash
git clone <repository-url>
cd CSPC_Capstone_Code-gen-z_Project
```

Create the environment using the provided configuration file:

```bash
conda env create -f environment.yml
```

Activate it:

```bash
conda activate capstone
```

## Running the Project :)

Once the environment is ready, run the complete workflow with:

```bash
snakemake --cores 1
```

Snakemake automatically executes the required steps in the correct order:

- Cleans the original dataset.
- Performs the statistical analysis and model fitting.
- Generates the plots.
- Creates the LaTeX tables.

The generated files are saved in the `results/` directory.

## Running the Tests :)

To check whether the main functions work correctly, run:

```bash
pytest
```

The tests cover data cleaning, the calculation of R², the mathematical models, and the recovery of exponential model parameters using simulated data.
  
## Output and Results  :)

After running the workflow, the `results/` directory contains:

| File | Description |
|---|---|
| `fit.csv` | Fitted model parameters, R² and RMSE |
| `tests.csv` | Results of the statistical tests |
| `residuals.csv` | Residuals from the exponential model |
| `fig_wc.png` | Comparison of experimental data and fitted models |
| `fig_qq.png` | Q-Q plot for residual normality assessment |
| `table_fit.tex` | LaTeX table of model fitting results |
| `table_tests.tex` | LaTeX table of statistical test results |

## Final Note  :)

This project brings together data processing, mathematical modelling, and statistical methods in one reproducible workflow. Besides comparing two different models, it provides an opportunity to understand how statistical analysis can be applied to a real-world materials science problem.

**Project:** CSPC Capstone Project  
**Team:** Code Gen-Z

