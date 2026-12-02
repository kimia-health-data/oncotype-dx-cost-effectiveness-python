import numpy as np
import pandas as pd

# Load the cleaned dataset
df = pd.read_csv("cleaned_data.csv")

# Filter data by treatment strategy
onc_df = df[df["Strategy"] == "Oncotype_DX"]
std_df = df[df["Strategy"] == "Standard_Care"]

# Calculate mean cost and mean QALY per strategy
onc_mean_cost = float(onc_df["Total_Cost_EUR"].mean())
std_mean_cost = float(std_df["Total_Cost_EUR"].mean())
onc_mean_qaly = float(onc_df["QALY"].mean())
std_mean_qaly = float(std_df["QALY"].mean())

# Compute incremental cost, incremental QALY, and ICER
delta_cost = onc_mean_cost - std_mean_cost
delta_qaly = onc_mean_qaly - std_mean_qaly
icer = delta_cost / delta_qaly
wtp_threshold = 50000.0

print(f"Delta Cost: {delta_cost:.2f} EUR")
print(f"Delta QALY: {delta_qaly:.4f}")
print(f"ICER: {icer:.2f} EUR/QALY")
print(f"Within WTP ({wtp_threshold:.0f}): {icer <= wtp_threshold}")
