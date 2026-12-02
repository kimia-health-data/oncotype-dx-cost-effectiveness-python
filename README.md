
# Cost-Effectiveness Analysis of Oncotype DX in Breast Cancer

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)
![Health Economics](https://img.shields.io/badge/Health-Economics-008080)
![HTA](https://img.shields.io/badge/HTA-Cost--Effectiveness-2E8B57)

## Project Overview

This project explores the cost-effectiveness of Oncotype DX compared with standard care in breast cancer from a health economics perspective.

Developed as part of the ReDI School Python Foundation Final Project, it integrates data preprocessing, descriptive health economic evaluation, and data visualization into a structured Python workflow.

## Research Objectives

- Clean and preprocess patient-level data.
- Compare healthcare costs and quality-adjusted life years (QALYs).
- Estimate incremental costs and incremental effectiveness.
- Calculate the Incremental Cost-Effectiveness Ratio (ICER).
- Assess cost-effectiveness using an illustrative willingness-to-pay (WTP) threshold.
- Visualize economic outcomes using a cost-effectiveness plane.

## Dataset

The analysis uses a breast cancer dataset containing the following variables:

| Variable | Description |
|---|---|
| Patient_ID | Patient identifier |
| Age | Patient age |
| Strategy | Oncotype DX or Standard Care |
| Chemo_Assigned | Chemotherapy assignment |
| Total_Cost_EUR | Total healthcare costs in euros |
| QALY | Quality-adjusted life years |

The previously saved cleaning results include 200 observations, with 100 observations per strategy.

Dataset provenance, publication permissions, costing perspective, price year, and time horizon must be confirmed before public data release.

## Methodology

### 1. Data Cleaning and Preprocessing

- Duplicate identification and removal
- Missing-value assessment and imputation
- Standardization of categorical variables
- Identification of implausible values
- Cost outlier assessment
- Descriptive statistical analysis

### 2. Health Economic Evaluation

The analysis compares mean costs and mean QALYs between the two strategies.

The incremental cost-effectiveness ratio is calculated as:

$$
ICER = \frac{Cost_{OncotypeDX}-Cost_{StandardCare}}{QALY_{OncotypeDX}-QALY_{StandardCare}}
$$

An illustrative willingness-to-pay threshold of EUR 50,000 per QALY is used for educational purposes.

### 3. Data Visualization

- Cost-effectiveness plane
- Willingness-to-pay threshold line
- Mean healthcare cost comparison
- Visualization of incremental economic outcomes

## Preliminary Results

The previously saved notebook outputs report the following results:

| Outcome | Result |
|---|---:|
| Mean cost - Oncotype DX | EUR 48,484.14 |
| Mean cost - Standard Care | EUR 56,469.78 |
| Incremental cost | -EUR 7,985.64 |
| Incremental QALYs | +0.2623 |
| ICER | Approximately -EUR 30,442/QALY |

In this descriptive analysis, Oncotype DX appears to be a dominant strategy, associated with lower mean costs and higher mean QALYs.

These preliminary results require confirmation through a complete reproducibility check.

## Repository Structure

Planned repository structure:

```text
oncotype-dx-cost-effectiveness-python/
├── README.md
├── requirements.txt
├── .gitignore
├── cleaning.ipynb
├── icer_analysis.py
├── Visualization.ipynb
├── docs/
└── figures/
```

## Technologies and Tools

- Python
- Pandas
- NumPy
- Matplotlib
- OpenPyXL
- Jupyter Notebook
- Git and GitHub

## Installation and Reproducibility

Once the project files and requirements are available, install the required dependencies:

```bash
pip install -r requirements.txt
```

Execute the project in the following order:

1. Run `cleaning.ipynb` using an authorized input dataset.
2. Generate the cleaned CSV dataset.
3. Execute `icer_analysis.py`.
4. Run `Visualization.ipynb`.

## Limitations

- This project is intended for educational and methodological demonstration.
- The analysis is based on unadjusted group comparisons.
- Missing-value imputation and outlier handling may influence the results.
- The willingness-to-pay threshold is illustrative and does not represent an official German reimbursement threshold.
- Probabilistic sensitivity analysis and causal inference are not currently implemented.
- The findings should not be interpreted as clinical recommendations or definitive reimbursement evidence.

## Future Development

- Incremental Net Monetary Benefit (INMB)
- Deterministic sensitivity analysis
- Probabilistic sensitivity analysis
- Cost-effectiveness acceptability curves
- Automated data validation and reproducibility testing

## Authors

- Kimia Pourmohammadi
- Sara Omidi

## Acknowledgements

Developed as part of the Python Foundation program at ReDI School of Digital Integration.

## Project Status

Under development — December 2026.

**Research Areas:** Health Economics | Health Technology Assessment (HTA) | Health Economics and Outcomes Research (HEOR) | Cost-Effectiveness Analysis | Healthcare Data Analytics

## Economic Outcome Visualizations

### Cost-Effectiveness Plane

![Cost-Effectiveness Plane](figures/ce_plane.png)

Oncotype DX demonstrates lower costs and higher QALYs compared with standard care in this synthetic dataset.

### Mean Healthcare Cost Comparison

![Mean Healthcare Cost Comparison](figures/mean_cost_comparison.png)

The results illustrate potential cost savings in this educational scenario.

### Data Privacy Statement

All patient-level data used in this project are synthetic and were created for educational purposes. No real patient records are included.
