# analysis/statistical_tests.py
# ------------------------------------------------------------------
# Módulo responsável pela Validação Estatística (Testes de Hipótese).
#
# Objetivo:
# Confirmar matematicamente se as diferenças observadas nos gráficos
# são significativas ou fruto do acaso.
#
# Método:
# Utiliza o Teste T de Student para amostras independentes (Welch's t-test),
# assumindo que as variâncias dos grupos podem ser diferentes (equal_var=False).
#
# Critério de Decisão:
# - Se p-value < 0.05: Rejeita-se a hipótese nula (há diferença significativa).
# - Se p-value >= 0.05: Não há evidência suficiente para afirmar diferença.
# ------------------------------------------------------------------

import os
import pandas as pd
from scipy.stats import ttest_ind

RESULTS_DIR = "results/logs/"


def t_test_from_csv(csv_file, value_a, value_b, label, col_name="value"):
    """
    Realiza e imprime o resultado do teste t-student entre dois grupos de dados.

    Args:
        csv_file (str): Nome do arquivo de log contendo os dados.
        value_a (str/float): Valor identificador do primeiro grupo (Grupo Controle).
        value_b (str/float): Valor identificador do segundo grupo (Grupo Experimental).
        label (str): Rótulo descritivo para o teste (ex: "Seleção: Torneio vs Roleta").
        col_name (str): Nome da coluna no CSV usada para filtrar os grupos.
    """
    path = os.path.join(RESULTS_DIR, csv_file)

    # 1. Verificação de existência do arquivo
    if not os.path.exists(path):
        print(f"[ERRO] Arquivo não encontrado: {csv_file}. Pulando teste '{label}'.")
        print("=" * 60)
        return

    df = pd.read_csv(path)

    # 2. Filtragem dos Grupos
    try:
        group_a = df[df[col_name].astype(str) == str(value_a)]["best_cost"]
        group_b = df[df[col_name].astype(str) == str(value_b)]["best_cost"]
    except KeyError:
        print(f"[ERRO] Coluna '{col_name}' não encontrada no arquivo {csv_file}.")
        return

    # 3. Verificação de integridade dos dados
    if len(group_a) == 0 or len(group_b) == 0:
        print(f"[AVISO] Um dos grupos está vazio para '{label}'.")
        return

    # 4. Execução do Teste Estatístico (Welch's t-test)
    t_stat, p_value = ttest_ind(group_a, group_b, equal_var=False)

    # 5. Exibição dos Resultados
    print("=" * 60)
    print(f"TESTE T: {label}")
    print(f"Arquivo: {csv_file}")
    print(f"Comparacao: '{col_name}' == {value_a}  vs  {value_b}")
    print(f"Medias: A={group_a.mean():.2f} vs B={group_b.mean():.2f}")
    print(f"Estatistica t = {t_stat:.4f}")
    print(f"p-value = {p_value:.6f}")

    if p_value < 0.05:
        print("Conclusao: Diferenca ESTATISTICAMENTE SIGNIFICATIVA (alpha = 5%).")
    else:
        print("Conclusao: NAO ha diferenca estatisticamente significativa.")
    print("=" * 60)
    print()


def t_test_between_algorithms(csv_file_a, csv_file_b, label):
    """
    Realiza teste t-student (Welch) entre dois algoritmos diferentes,
    usando seus respectivos arquivos de escalabilidade.
    """
    path_a = os.path.join(RESULTS_DIR, csv_file_a)
    path_b = os.path.join(RESULTS_DIR, csv_file_b)

    if not os.path.exists(path_a) or not os.path.exists(path_b):
        print(f"[AVISO] Arquivos nao encontrados para o teste '{label}'.")
        return

    df_a = pd.read_csv(path_a)
    df_b = pd.read_csv(path_b)

    group_a = df_a["best_cost"]
    group_b = df_b["best_cost"]

    t_stat, p_value = ttest_ind(group_a, group_b, equal_var=False)

    print("=" * 60)
    print(f"TESTE T ENTRE ALGORITMOS: {label}")
    print(f"Arquivos: {csv_file_a} vs {csv_file_b}")
    print(f"Medias: A={group_a.mean():.2f} vs B={group_b.mean():.2f}")
    print(f"Estatistica t = {t_stat:.4f}")
    print(f"p-value = {p_value:.6f}")

    if p_value < 0.05:
        print("Conclusao: Diferenca ESTATISTICAMENTE SIGNIFICATIVA (alpha = 5%).")
    else:
        print("Conclusao: NAO ha diferenca estatisticamente significativa.")
    print("=" * 60)
    print()


if __name__ == "__main__":
    # --------------------------------------------------------------
    # TESTES INTERNOS DOS ALGORITMOS (VALIDAÇÃO DE OPERADORES)
    # --------------------------------------------------------------

    # 1. AG — Seleção: Torneio vs Roleta
    t_test_from_csv(
        csv_file="ga_st70_analysis2.csv",
        value_a="torneio",
        value_b="roleta",
        label="AG - Selecao",
        col_name="value"
    )

    # 2. AG — População: Impacto do aumento de tamanho
    t_test_from_csv(
        csv_file="ga_st70_analysis1.csv",
        value_a="50_300",
        value_b="100_300",
        label="AG - Populacao (50 vs 100)",
        col_name="value"
    )

    # 3. ACO — Parâmetros: Sensibilidade ao Alpha
    t_test_from_csv(
        csv_file="aco_st70_analysis.csv",
        value_a="1.0_5.0",
        value_b="2.0_5.0",
        label="ACO - Parametro Alpha (1.0 vs 2.0)",
        col_name="value"
    )

    # 4. AG — Mutação: Comparação de Operadores
    t_test_from_csv(
        csv_file="ga_st70_analysis3.csv",
        value_a="inversion",
        value_b="swap",
        label="AG - Operador de Mutacao (Inversion vs Swap)",
        col_name="mutation_type"
    )

    # 5. AG — Elitismo: Validação da estratégia
    t_test_from_csv(
        csv_file="ga_st70_analysis4.csv",
        value_a="0.0",
        value_b="0.05",
        label="AG - Elitismo (Sem Elitismo vs 5%)",
        col_name="elite_rate"
    )

    # --------------------------------------------------------------
    # TESTES ENTRE ALGORITMOS (COMPARAÇÃO FINAL)
    # --------------------------------------------------------------

    t_test_between_algorithms(
        csv_file_a="ga_scalability.csv",
        csv_file_b="aco_scalability.csv",
        label="GA vs ACO"
    )

    t_test_between_algorithms(
        csv_file_a="ga_scalability.csv",
        csv_file_b="sa_scalability.csv",
        label="GA vs SA"
    )

    t_test_between_algorithms(
        csv_file_a="aco_scalability.csv",
        csv_file_b="sa_scalability.csv",
        label="ACO vs SA"
    )
