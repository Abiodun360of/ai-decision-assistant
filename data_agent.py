import pandas as pd
from scipy.stats import chi2_contingency

def analyze_data():
    df = pd.read_csv("data/sample_data.csv")
    # create a table counting crime types by shift
    contingency = pd.crosstab(df["shift"], df["crime_type"])
    chi2, p, dof, expected = chi2_contingency(contingency)
    return {
        "chi_square": chi2,
        "p_value": p,
        "interpretation": "Significant pattern detected" if p < 0.05 else "No significant pattern"
    }
