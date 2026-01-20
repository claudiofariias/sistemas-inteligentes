# analysis/statistical_tests.py

import os
import pandas as pd
from scipy.stats import ttest_ind

RESULTS_DIR = "results/logs/"

def t_test_from_csv(csv_file, value_a, value_b, label):
    df = pd.read_csv(os.path.join(RESULTS_DIR, csv_file))

    group_a = df[df["value"] == value_a]["best_cost"]
    group_b = df[df["value"] == value_b]["best_cost"]

    t_stat, p_value = ttest_ind(group_a, group_b, equal_var=False)

    print("=" * 60)
    print(f"Teste t – {label}")
    print(f"Grupo A: {value_a}")
    print(f"Grupo B: {value_b}")
    print(f"t = {t_stat:.4f}")
    print(f"p-value = {p_value:.6f}")

    if p_value < 0.05:
        print("Conclusão: Diferença estatisticamente significativa (α = 5%).")
    else:
        print("Conclusão: NÃO há diferença estatisticamente significativa.")
    print("=" * 60)
    print()


if __name__ == "__main__":

    # 🔹 AG — Seleção: torneio vs roleta
    t_test_from_csv(
        csv_file="ga_st70_analysis2.csv",
        value_a="torneio",
        value_b="roleta",
        label="AG – Seleção (st70)"
    )

    # 🔹 AG — População/Gerações (exemplo)
    t_test_from_csv(
        csv_file="ga_st70_analysis1.csv",
        value_a="100_500",
        value_b="200_500",
        label="AG – População (st70)"
    )

    # 🔹 ACO — Parâmetros alpha/beta (exemplo)
    t_test_from_csv(
        csv_file="aco_st70_analysis.csv",
        value_a="1.0_5.0",
        value_b="2.0_5.0",
        label="ACO – Parâmetros α e β (st70)"
    )
