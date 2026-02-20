# ⚽ Previsão de Resultados do Corinthians — Brasileirão (2023–2024)

Projeto de Machine Learning para **prever o resultado (Vitória/Empate/Derrota)** do Corinthians em partidas do Campeonato Brasileiro, usando features baseadas no desempenho recente (janelas de 3 e 5 jogos) **sem vazamento de dados**.

## 🎯 Objetivo
Dado o histórico de partidas do Brasileirão, estimar o resultado do Corinthians nas próximas partidas:
- **V**: Vitória do Corinthians
- **E**: Empate
- **D**: Derrota do Corinthians

## 📦 Dataset
- Dataset: **Brasileirão (2023–2024)**
- Formato: CSV
- Principais colunas utilizadas (após padronização):
  - `date`, `round`
  - `home_team`, `away_team`
  - `home_goals`, `away_goals`

> Observação: o repositório não versiona o CSV por padrão (ver `.gitignore`).  
Coloque o arquivo em: `data/raw/brasileirao.csv`

## 🧠 Abordagem
### 1) Análise Exploratória (EDA)
Notebook: `notebooks/01_eda.ipynb`
- distribuição de resultados do Corinthians (V/E/D)
- comparação **mandante vs visitante**
- evolução dos resultados por rodada/ano

### 2) Feature Engineering (sem data leakage)
Notebook: `notebooks/02_features.ipynb`
Features com janelas de **3** e **5** partidas anteriores:
- média de gols pró
- média de gols contra
- média de pontos (3=vitória, 1=empate, 0=derrota)
- indicador de mando de campo (home/away)

Para evitar vazamento de dados, as estatísticas usam `shift(1)` antes do rolling.

### 3) Modelagem e Avaliação
Notebook: `notebooks/03_modelo.ipynb`
Modelos avaliados:
- **Logistic Regression** (baseline)
- **Random Forest** (não-linear)

Split temporal: `shuffle=False` (treino no passado → teste no futuro).

## 📁 Estrutura do projeto
ml-brasileirao-corinthians/
├── data/
│ ├── raw/
│ └── processed/
├── notebooks/
│ ├── 01_eda.ipynb
│ ├── 02_features.ipynb
│ └── 03_modelo.ipynb
├── src/
│ ├── features.py
│ ├── model.py
│ └── utils.py
├── requirements.txt
├── .gitignore
└── README.md

## ▶️ Como rodar (Windows)
### 1) Criar ambiente virtual
```bash
py -3.12 -m venv .venv
.\.venv\Scripts\activate

2) Instalar dependências
pip install -r requirements.txt

3) Rodar notebooks

Abra no VS Code (extensão Jupyter) e execute:

notebooks/01_eda.ipynb

notebooks/02_features.ipynb

notebooks/03_modelo.ipynb