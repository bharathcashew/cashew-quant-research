"""Render every notebook to static HTML and write an index page into public/.

Used by Vercel as the build step (see vercel.json). Run locally with:
    pip install nbconvert && python build_site.py
"""
import html
import nbformat
from pathlib import Path

from nbconvert import HTMLExporter

ROOT = Path(__file__).parent
OUT = ROOT / "public"

SECTIONS = [
    ("ml-trading-signals", "ML trading signals"),
    ("sentiment-llm-research", "Sentiment and LLM research"),
    ("case-studies", "Case studies"),
]

DESCRIPTIONS = {
    "benzinga-ml-trade-signals": "Benzinga bars, TA-Lib indicators, and random forest / gradient boosting signal models across 19 tickers, with backtest metrics.",
    "benzinga-api-exploration": "Tour of the Benzinga data API: ratings, price history, quotes, fundamentals and news.",
    "gemini-predictive-analysis": "yfinance financials plus scraped news, scored by Gemini against a rubric.",
    "momentum-breakout-ibkr": "Momentum breakout on SPY minute bars, with a test order through Interactive Brokers.",
    "ema-scalping-backtest": "EMA crossover scalping signal backtested with backtesting.py.",
    "oanda-trading-bot": "Candle signal wired to the OANDA v20 API with a scheduler.",
    "finbert-news-sentiment": "FinBERT sentiment on financial headlines, compared with VADER.",
    "vader-news-sentiment": "Rule-based VADER sentiment on ticker news.",
    "gemini-stock-research": "Gemini summaries of company news and financials.",
    "gemini-vs-gpt-comparison": "Gemini Pro vs GPT-3.5, GPT-4 and GPT-4 Turbo on trading questions.",
    "01-earnings-surprise-price-reaction": "Earnings surprise by sector and price reaction around announcements.",
    "04-trade-backtest-monte-carlo": "Trade backtest with Monte Carlo simulation of returns.",
    "06-capm-portfolio-optimization": "CAPM returns and max-Sharpe portfolio optimization, plus best ETF to add.",
    "08-stoch-rsi-macd-strategy": "Stochastic, RSI and MACD signals alone and combined, backtested from $10k.",
    "08b-stoch-rsi-macd-48h-window": "Same indicator combo with a 48-hour signal window.",
}

PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cashew Quant Research</title>
<style>
 body {{ font-family: -apple-system, system-ui, Segoe UI, Roboto, sans-serif; max-width: 860px;
        margin: 48px auto; padding: 0 20px; color: #1d1d1f; line-height: 1.5; }}
 h1 {{ margin-bottom: 4px; }} .sub {{ color: #6e6e73; margin-top: 0; }}
 h2 {{ margin-top: 40px; border-bottom: 1px solid #e5e5ea; padding-bottom: 6px; }}
 ul {{ list-style: none; padding: 0; }} li {{ margin: 14px 0; }}
 a {{ color: #0a66c2; text-decoration: none; font-weight: 600; }} a:hover {{ text-decoration: underline; }}
 .d {{ display: block; color: #3a3a3c; font-size: 0.95em; }}
 footer {{ margin-top: 56px; color: #8e8e93; font-size: 0.85em; }}
</style></head><body>
<h1>Cashew Quant Research</h1>
<p class="sub">Research notebooks behind Cashew Capital: trade signals, sentiment, and strategy backtests.</p>
{body}
<footer>Personal research for learning and idea generation. Not investment advice.
 Source: <a href="https://github.com/bharathcashew/cashew-quant-research">GitHub</a></footer>
</body></html>
"""


def main():
    OUT.mkdir(exist_ok=True)
    exporter = HTMLExporter(template_name="lab")
    parts = []
    for folder, title in SECTIONS:
        items = []
        for nb_path in sorted((ROOT / folder).glob("*.ipynb")):
            nb = nbformat.read(nb_path, as_version=4)
            # Colab-only widget state breaks nbconvert rendering on some notebooks
            nb.metadata.pop("widgets", None)
            body, _ = exporter.from_notebook_node(nb)
            (OUT / folder).mkdir(exist_ok=True)
            out_file = OUT / folder / f"{nb_path.stem}.html"
            out_file.write_text(body)
            desc = DESCRIPTIONS.get(nb_path.stem, "")
            items.append(
                f'<li><a href="{folder}/{nb_path.stem}.html">{html.escape(nb_path.stem)}</a>'
                f'<span class="d">{html.escape(desc)}</span></li>'
            )
            print("rendered", out_file.relative_to(ROOT))
        parts.append(f"<h2>{title}</h2><ul>{''.join(items)}</ul>")
    (OUT / "index.html").write_text(PAGE.format(body="\n".join(parts)))
    print("wrote public/index.html")


if __name__ == "__main__":
    main()
