# Comparação de Meta-heurísticas para o TSP: Algoritmo Genético, Colônia de Formigas e Simulated Annealing

Este projeto implementa e compara três meta-heurísticas amplamente utilizadas para problemas de otimização combinatória — **Algoritmo Genético (AG)**, **Otimização por Colônia de Formigas (ACO)** e **Simulated Annealing (SA)** — aplicadas ao clássico **Problema do Caixeiro Viajante (TSP)**.

O objetivo é analisar o desempenho de ambos os algoritmos em termos de qualidade da solução (custo da rota) e tempo de execução, variando parâmetros críticos e utilizando instâncias padronizadas da biblioteca TSPLIB.

---

## 📂 Estrutura do Projeto

O código está organizado de forma modular para separar a lógica dos algoritmos, a execução dos experimentos e a análise dos dados:

* **`core/`**: Funcionalidades essenciais (leitura de arquivos `.tsp`, cálculo de distância euclidiana, função de custo).
* **`genetic_algorithm/`**: Implementação completa do AG (população, seleção, cruzamento OX/PMX, mutação Swap/Inversion, elitismo).
* **`second_algorithm/`**: Implementação completa do ACO (formigas, matriz de feromônios, heurística).
* **`third_algorithm/`**: Implementação do Simulated Annealing (busca local, resfriamento, operadores de vizinhança).
* **`experiments/`**: Scripts de execução em lote. Responsáveis por rodar os algoritmos repetidamente (30x) e gerar logs de dados.
* **`analysis/`**: Scripts de visualização e estatística. Geram gráficos (Boxplots, Linhas, Mapas) e testes de hipótese (Teste T).
* **`data/`**: Diretório onde devem ser colocados os arquivos de instância (`.tsp`).
* **`results/`**: Diretório de saída gerado automaticamente.
    * `logs/`: Contém os arquivos `.csv` com os dados brutos.
    * `figures/`: Contém as imagens `.png` geradas pelos scripts de análise.

---

## 🛠️ Instalação e Pré-requisitos

1.  **Requisitos do Sistema:**
    * Python 3.8 ou superior.

2.  **Instalação das Dependências:**
    Na raiz do projeto, execute:
    ```bash
    pip install -r requirements.txt
    ```
    *Bibliotecas utilizadas: `numpy`, `matplotlib`, `seaborn`, `pandas`, `scipy`.*

3.  **Configuração dos Dados:**
    Crie uma pasta chamada `data` na raiz do projeto e adicione os arquivos das instâncias do TSP (formato TSPLIB):
    * `st70.tsp`
    * `eil101.tsp`
    * `ch130.tsp`

---

## 🚀 Guia de Execução

Para reproduzir o estudo, execute os comandos abaixo sequencialmente a partir da **raiz do projeto**.

### Fase 1: Execução dos Experimentos (Geração de Logs)

Estes scripts realizam a coleta de dados (Grid Search e testes de robustez).

**1. Calibragem do Algoritmo Genético (AG):**
```bash
# Análise 1: Tamanho da População vs. Número de Gerações
python -m experiments.run_ga_analysis_1

# Análise 2: Comparação de Métodos de Seleção (Torneio vs. Roleta)
python -m experiments.run_ga_analysis_2

# Análise 3: Operadores (Swap vs. Inversion) e Taxas de Mutação
python -m experiments.run_ga_analysis_3

# Análise 4: Impacto da Taxa de Elitismo
python -m experiments.run_ga_analysis_4
```

**2. Calibragem do ACO:**
```bash
# Análise Paramétrica: Peso do Feromônio (Alpha) e da Heurística (Beta)
python -m experiments.run_aco_analysis
```
**3. Calibragem do Simulated Annealing (SA):**
```bash
# Análise Paramétrica: Vizinhança (swap vs inversion) e Cooling Rate
python -m experiments.run_sa_analysis
```

**4. Coleta de Dados de Convergência:**
```bash
# Gera o histórico passo-a-passo (geração a geração) para os gráficos de linha
python -m experiments.run_convergence_data
```

**5. Comparação Final e Escalabilidade:**
```bash
# Executa AG, ACO e SA nas instâncias st70, eil101 e ch130
python -m experiments.run_scalability
python -m experiments.run_final_comparison_aco
python -m experiments.run_final_comparison_sa
```

### Fase 2: Análise de Resultados (Geração de Gráficos)

Após a conclusão da Fase 1, os arquivos .csv estarão na pasta results/logs/. Execute os scripts abaixo para transformá-los em visualizações.

**1. Gerar Boxplots (Análise Estatística Visual):** Gera gráficos comparativos de distribuição de custos para todas as análises de parâmetros.
```bash
python -m analysis.boxplots
```

**2. Gerar Curvas de Convergência:** Gera gráficos de linha mostrando a evolução da Melhor Solução e da Média da População ao longo do tempo.
```bash
python -m analysis.convergence_plots
```

**3. Visualização das Rotas (Mapas 2D):** Gera representações espaciais das melhores rotas encontradas para cada instância, permitindo análise qualitativa (ex: verificação de cruzamento de arestas).
```bash
python -m analysis.plot_best_routes
```

**4. Validação Estatística:** Realiza o Teste T de Student (Welch's t-test) para confirmar matematicamente se as diferenças observadas entre os grupos são estatisticamente significativas (p < 0.05).

```bash
python -m analysis.statistical_tests
```

### 📊 Resultados Esperados
Ao final da execução, verifique a pasta `results/figures/`. Você encontrará:
1. `boxplot_*.png`: Comparações de desempenho e robustez (AG vs ACO vs SA).
2. `convergence_*.png`: Gráficos mostrando a velocidade de aprendizado dos algoritmos.
3. `map_route_*.png`: Desenhos das rotas otimizadas sobre as coordenadas das cidades.

O terminal exibirá os resultados dos testes estatísticos, confirmando quais configurações superaram as outras com confiança estatística.

### 📝 Autores
Projeto desenvolvido para fins acadêmicos de estudo comparativo de meta-heurísticas.