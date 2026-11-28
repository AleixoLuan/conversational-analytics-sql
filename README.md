# 📊 Conversational Analytics SQL

Projeto de análise de dados e métricas de atendimento conversacional (Bot vs. Humano) utilizando **SQLite** e **Python**.

## 📸 Demonstração no Terminal

## 🎯 Objetivo
Simular um banco de dados relacional de uma plataforma de atendimento multicanal (WhatsApp, Instagram e Webchat) e extrai indicadores estratégicos de negócio por meio de consultas SQL estruturadas.

## 📸 Demonstração no Terminal

<img width="766" height="402" alt="image" src="https://github.com/user-attachments/assets/263a81da-3273-4b62-aadc-ca04bca20112" />


## 🛠️ Tecnologias Utilizadas
* **Python 3** (biblioteca nativa `sqlite3`)
* **SQL** (Modelagem relacional, `JOIN`, `GROUP BY`, `CASE WHEN`, `ROUND` e `CTE`)

## 📁 Estrutura do Projeto
* `setup_db.py`: Cria as tabelas relacionais (`clientes` e `tickets`) e popula o banco com registros simulados.
* `queries.sql`: Contém as consultas analíticas para extração de KPIs (taxa de retenção no bot, CSAT médio por canal e tempo de resposta).
* `analytics.py`: Lê o arquivo `.sql`, executa as consultas no banco e exibe os relatórios no terminal.

## 🚀 Como Executar Localmente
1. Clone este repositório:
   ```bash
   git clone https://github.com
   cd conversational-analytics-sql

```
1.  Gere e popule o banco de dados:```bash
python setup_db.py
