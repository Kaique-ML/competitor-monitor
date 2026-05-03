"""Analisa dados dos concorrentes com GPT-4o e gera insights."""
import openai
import json
import os

client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def analyze_competitor_data(data: list[dict], our_prices: dict) -> dict:
    summary = json.dumps(data[:20], ensure_ascii=False)
    prompt = f"""Analise os dados de preços dos concorrentes e gere insights acionáveis:

Dados dos concorrentes:
{summary}

Nossos preços de referência:
{json.dumps(our_prices, ensure_ascii=False)}

Gere um briefing com:
1. Produtos onde estamos acima do concorrente
2. Oportunidades de precificação
3. Alertas de produtos com queda > 5%
4. Recomendações de ação imediata

Responda em JSON: {{"alertas": [...], "oportunidades": [...], "recomendacoes": [...]}}"""

    resp = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1000,
    )
    return json.loads(resp.choices[0].message.content)
