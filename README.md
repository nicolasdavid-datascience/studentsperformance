# 🎓 Students Performance — Análise de Desempenho Escolar

Este projeto tem como objetivo transformar um simples arquivo CSV de notas de alunos em **informações úteis**, permitindo que a escola compreenda **quais fatores influenciam o desempenho dos estudantes** e como melhorar a performance geral.

---

## 🚀 Acesso ao Projeto

Você pode visualizar e testar o notebook Jupyter localmente em sua máquina. O projeto está estruturado com notebooks e scripts para fácil exploração e análise.

---

## 📋 Estrutura do Projeto

```text
projeto_analise_dados/
├── data/ # Dados brutos do CSV
│ └── students_performance.csv
├── notebooks/ # Notebooks para exploração e gráficos
│ ├── 01_exploracao.ipynb
│ └── 02_graficos_analise.ipynb
├── outputs/ # Saída dos gráficos
│ └── graficos/
├── scripts/ # Scripts Python para carregamento e tratamento de dados
│ ├── load_data.py
│ └── tratamento.py
├── tabelas/ # Dados tratados e salvos em CSV
│ └── dados_tratados.csv
└── README.md # Este arquivo
```
---

## ✨ Funcionalidades

- **Carregamento de dados:** leitura do CSV original com `pandas`.
- **Tratamento de dados:** padronização de colunas e tradução para português, cálculo da média geral e classificação de desempenho.
- **Análises descritivas:** estatísticas como média, desvio padrão, mínimo e máximo.
- **Visualizações:** histogramas, gráficos de barras por gênero, desempenho e correlação entre notas.
- **Exportação de resultados:** CSV com dados tratados e gráficos para apresentação.

---

## 📚 Storytelling / Insights

O projeto permite responder perguntas importantes para a escola:

- Quais fatores influenciam o desempenho dos alunos?
- Como a participação em cursos preparatórios impacta as notas?
- Existem diferenças de desempenho entre gêneros ou grupos étnicos?
- Como políticas de alimentação e apoio escolar influenciam a performance?

> ⚠️ Observação: alguns gráficos e análises adicionais podem ser encontrados no notebook `02_graficos_analise.ipynb`.

---

## 🛠️ Tecnologias Utilizadas

>![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
>![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
>![Matplotlib](https://img.shields.io/badge/Matplotlib-000000?style=for-the-badge&logo=matplotlib&logoColor=white)
>![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)

---

## 🎬 Demonstração do Projeto

1. **Carregamento dos dados:** o CSV é lido e exibido.
2. **Tratamento dos dados:** colunas renomeadas, valores traduzidos, cálculo de média geral e classificação de desempenho.
3. **Análise estatística:** métricas como média, desvio padrão e mínimo/máximo são apresentadas.
4. **Visualizações:** gráficos de distribuição e comparações são gerados.
5. **Exportação:** dados tratados salvos em `outputs/tabelas` e gráficos em `outputs/graficos`.

---

## ✉️ Contato

Para dúvidas ou sugestões, entre em contato com o desenvolvedor.

## Desenvolvedor
| [<img loading="lazy" src="https://github.com/user-attachments/assets/67049ae6-daaf-4374-955c-c96e04310e6e?v=4" width=115><br><sub>Nicolas David</sub>](https://github.com/nicolasdavid-datascience) |
| :---: |

---

## 📜 Licença

Este projeto é open-source e está disponível para uso livre.