import pandas as pd
from rules import classify_status

df = pd.read_excel("analises_oleo.xlsx")

df = df.dropna(subset=[
    "Ferro","Cobre","Silício",
    "Sódio","PQ Index",
    "KF Volumétrico","Visual"
])

def convert_row(row):
    return {
        "ferro": row["Ferro"],
        "cobre": row["Cobre"],
        "silicio": row["Silício"],
        "sodio": row["Sódio"],
        "pq_index": row["PQ Index"],
        "kf_volumetrico": row["KF Volumétrico"],
        "visual": str(row["Visual"])
    }

# APPLY MODEL
df["status_predicted"], df["score"], df["reasons"] = zip(*df.apply(
    lambda row: classify_status(convert_row(row)),
    axis=1
))

# DISTRIBUTION
print("\n Distribution:")
print(df["status_predicted"].value_counts())

# VALIDATION
df_compare = df.dropna(subset=["status_oleo"]).copy()

print("\n Comparison:")
print(df_compare[["status_oleo", "status_predicted"]])

print("\n Accuracy:")
print((df_compare["status_oleo"] == df_compare["status_predicted"]).mean())

print("\nConfusion insight:")
print("False Negatives:",
    len(df_compare[(df_compare["status_oleo"]=="Observação") &
        (df_compare["status_predicted"]=="Normal")]))

print("False Positives:",
    len(df_compare[(df_compare["status_oleo"]=="Normal") &
        (df_compare["status_predicted"]=="Observação")]))