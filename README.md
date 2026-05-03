# 🔍 Bot Monitor de Concorrentes
> Monitora preços, produtos e promoções de concorrentes com alertas inteligentes via IA

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)](https://python.org)
[![Playwright](https://img.shields.io/badge/Playwright-Async-45ba4b)](https://playwright.dev/python)
[![OpenAI](https://img.shields.io/badge/GPT--4o-Análise-412991?logo=openai)](https://openai.com)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit)](https://streamlit.io)

## 🎯 Sobre

Sistema de **inteligência competitiva automatizada**. Monitora preços, lançamentos de produtos e promoções dos principais concorrentes, analisa os dados com IA e envia briefings diários para a equipe de vendas.

## 🛠️ Stack

| Componente | Tech |
|-----------|------|
| Coleta | Playwright (async) |
| Análise | GPT-4o (insights automáticos) |
| Dashboard | Streamlit + Plotly |
| Alertas | Slack + WhatsApp |
| Banco | PostgreSQL + Redis |

## 🚀 Rodando

```bash
git clone https://github.com/Kaique-ML/competitor-monitor
cd competitor-monitor

cp .env.example .env
docker compose up --build
# Dashboard: http://localhost:8501
```

## ⚙️ Configuração

```yaml
concorrentes:
  - nome: "Empresa A"
    url: "https://empresaA.com.br"
    monitorar: [precos, lancamentos, promocoes]

alertas:
  queda_preco_threshold: 5%
  novo_produto: true
  promocao_detectada: true

briefing:
  horario: "08:00"
  canais: [slack, whatsapp, email]
  resumo_ia: true
```

---
**Gabriel Kaique Portel Silva** | [LinkedIn](https://linkedin.com/in/gabriel-kaique-881475284) | [GitHub](https://github.com/Kaique-ML)
