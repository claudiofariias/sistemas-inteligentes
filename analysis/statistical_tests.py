# analysis/statistical_tests.py

import os
import pandas as pd
from scipy.stats import ttest_ind

RESULTS_DIR = "results/logs/"

def t_test_from_csv(csv_file, value_a, value_b, label, col_name="value"):
    """
    Realiza o teste t-student entre dois grupos definidos por 'col_name'.
    """
    path = os.path.join(RESULTS_DIR, csv_file)
    
    # Verificação de segurança se o arquivo existe
    if not os.path.exists(path):
        print(f"[ERRO] Arquivo não encontrado: {csv_file}. Pulando teste '{label}'.")
        print("=" * 60)
        return

    df = pd.read_csv(path)

    # Filtragem segura (converte para string se necessário para comparar)
    # Garante que estamos comparando tipos compatíveis
    try:
        group_a = df[df[col_name].astype(str) == str(value_a)]["best_cost"]
        group_b = df[df[col_name].astype(str) == str(value_b)]["best_cost"]
    except KeyError:
        print(f"[ERRO] Coluna '{col_name}' não encontrada no arquivo {csv_file}.")
        return

    if len(group_a) == 0 or len(group_b) == 0:
        print(f"[AVISO] Um dos grupos está vazio para '{label}'. Verifique os valores {value_a} e {value_b}.")
        return

    t_stat, p_value = ttest_ind(group_a, group_b, equal_var=False)

    print("=" * 60)
    print(f"TESTE T: {label}")
    print(f"Arquivo: {csv_file}")
    print(f"Comparacao: '{col_name}' == {value_a}  vs  {value_b}")
    print(f"Medias: A={group_a.mean():.2f} vs B={group_b.mean():.2f}")
    print(f"Estatistica t = {t_stat:.4f}")
    print(f"p-value = {p_value:.6f}")

    # Correção do erro de Unicode: Usando "alpha" em vez do símbolo grego
    if p_value < 0.05:
        print("Conclusao: Diferenca ESTATISTICAMENTE SIGNIFICATIVA (alpha = 5%).")
    else:
        print("Conclusao: NAO ha diferenca estatisticamente significativa.")
    print("=" * 60)
    print()


if __name__ == "__main__":

    # 1. AG — Seleção: torneio vs roleta
    t_test_from_csv(
        csv_file="ga_st70_analysis2.csv",
        value_a="torneio",
        value_b="roleta",
        label="AG - Selecao",
        col_name="value"
    )

    # 2. AG — População (Exemplo: 50 vs 100 com 300 gerações)
    t_test_from_csv(
        csv_file="ga_st70_analysis1.csv",
        value_a="50_300",
        value_b="100_300",
        label="AG - Populacao (50 vs 100)",
        col_name="value"
    )

    # 3. ACO — Parâmetros (Alpha 1.0 vs 2.0 com Beta fixo 5.0)
    t_test_from_csv(
        csv_file="aco_st70_analysis.csv",
        value_a="1.0_5.0",
        value_b="2.0_5.0",
        label="ACO - Parametro Alpha (1.0 vs 2.0)",
        col_name="value"
    )

    # 4. AG — Mutação (Inversão vs Troca - Taxa 0.05)
    # Nota: Precisamos filtrar pelo nome da mutação
    t_test_from_csv(
        csv_file="ga_st70_analysis3.csv",
        value_a="inversion",
        value_b="swap",
        label="AG - Operador de Mutacao (Inversion vs Swap)",
        col_name="mutation_type"
    )

    # 5. AG — Elitismo (0% vs 5%)
    t_test_from_csv(
        csv_file="ga_st70_analysis4.csv",
        value_a="0.0",
        value_b="0.05",
        label="AG - Elitismo (Sem Elitismo vs 5%)",
        col_name="elite_rate"
    )
    
    # 6. Comparação Final (AG vs ACO na base st70)
    # Nota: Isso requer que o arquivo de escalabilidade tenha sido gerado
    # Vamos tentar ler o ga_scalability e aco_scalability se existirem e juntar,
    # mas para simplificar, faremos um teste manual se os arquivos existirem.
    # (Opcional para o relatório, mas bom ter)