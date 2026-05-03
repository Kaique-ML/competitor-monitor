"""Monitora preços e produtos dos concorrentes via Playwright."""
import asyncio
import yaml
from playwright.async_api import async_playwright
from datetime import datetime


class CompetitorMonitor:
    def __init__(self, config_path: str = "config/concorrentes.yaml"):
        with open(config_path) as f:
            self.config = yaml.safe_load(f)

    async def monitor_all(self) -> list[dict]:
        results = []
        async with async_playwright() as pw:
            browser = await pw.chromium.launch(headless=True)
            for concorrente in self.config["concorrentes"]:
                data = await self._scrape(browser, concorrente)
                results.extend(data)
            await browser.close()
        return results

    async def _scrape(self, browser, config: dict) -> list[dict]:
        page = await browser.new_page()
        await page.goto(config["url"], timeout=30000)
        produtos = []
        try:
            items = await page.query_selector_all(".product-card, .item-produto, [data-product]")
            for item in items[:50]:
                nome = await item.query_selector(".product-name, .nome")
                preco = await item.query_selector(".price, .preco")
                if nome and preco:
                    produtos.append({
                        "concorrente": config["nome"],
                        "url": config["url"],
                        "nome": (await nome.inner_text()).strip(),
                        "preco": (await preco.inner_text()).strip(),
                        "coletado_em": datetime.now().isoformat(),
                    })
        except Exception as e:
            print(f"Erro em {config['nome']}: {e}")
        await page.close()
        return produtos
