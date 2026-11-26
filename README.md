# Cashew Quant Research

This repo holds the research notebooks behind Cashew Capital, the investment fund I run. I built them in Google Colab while working out how to generate trade signals, measure market sentiment, and test strategies before putting real money behind them.

They are research notebooks, not production code. Some ideas worked, some didn't, and I've left the results in so you can see both.

## What's here

### ML trading signals (`ml-trading-signals/`)

| Notebook | What it does |
|---|---|
| `benzinga-ml-trade-signals.ipynb` | Pulls daily bars from the Benzinga API, computes MACD, RSI and stochastics with TA-Lib, labels buy/sell/short/cover signals, and compares random forest, gradient boosting and stacked models across 19 tickers. Includes a real-time polling loop and backtest metrics (Sharpe, max drawdown, profit factor, win rate). |
| `benzinga-api-exploration.ipynb` | Tour of the Benzinga data API: analyst ratings, price history, quotes, fundamentals and news. |
| `gemini-predictive-analysis.ipynb` | Combines yfinance financials with scraped news and asks Gemini to score a company against a rubric. |
| `momentum-breakout-ibkr.ipynb` | Momentum breakout strategy on SPY using minute bars and volume, plus a test order through Interactive Brokers (`ib_insync`). |
| `ema-scalping-backtest.ipynb` | EMA crossover scalping signal, plotted with Plotly and backtested with `backtesting.py`. |
| `oanda-trading-bot.ipynb` | Simple candle-pattern signal wired to the OANDA v20 API with a scheduler for automated FX orders. |

### Sentiment and LLM research (`sentiment-llm-research/`)

| Notebook | What it does |
|---|---|
| `finbert-news-sentiment.ipynb` | Scores financial news headlines with FinBERT (`yiyanghkust/finbert-tone`) and compares against VADER. |
| `vader-news-sentiment.ipynb` | Rule-based VADER sentiment on ticker news. |
| `gemini-stock-research.ipynb` | Uses Gemini to summarize company news and financials into a structured view. |
| `gemini-vs-gpt-comparison.ipynb` | Side-by-side look at Gemini Pro, GPT-3.5, GPT-4 and GPT-4 Turbo on trading questions: responses, moderation, and chat history handling. |

### Case studies (`case-studies/`)

Team case study work on market questions.

| Notebook | What it does |
|---|---|
| `01-earnings-surprise-price-reaction.ipynb` | Earnings surprise % by sector and how prices react around announcement dates, with correlation by ticker. |
| `04-trade-backtest-monte-carlo.ipynb` | Backtests a set of trades and runs a Monte Carlo simulation on returns. |
| `06-capm-portfolio-optimization.ipynb` | CAPM expected returns, Monte Carlo and SLSQP portfolio optimization for max Sharpe, then picks the best ETF to add. |
| `08-stoch-rsi-macd-strategy.ipynb` | Stochastic, RSI and MACD signals alone and combined, backtested from a $10k start, plus an IBKR API outline. |
| `08b-stoch-rsi-macd-48h-window.ipynb` | Same indicator combo with a 48-hour signal window. |

## Running them

Most notebooks open straight in Colab. Install what you need with:

```bash
pip install -r requirements.txt
```

TA-Lib needs its C library installed first (the Benzinga notebook shows how to do it in Colab).

API keys are read from environment variables, never stored in the notebooks:

| Variable | Used by |
|---|---|
| `BENZINGA_API_KEY` | Benzinga notebooks |
| `GEMINI_API_KEY` | Gemini notebooks |
| `OPENAI_API_KEY` | GPT comparison |
| `SENDER_EMAIL`, `SENDER_APP_PASSWORD` | Optional email step in case study 01 |

Case studies 01 and 04 read Excel files (Bloomberg pulls and a trade list) that aren't included here. Point `file_path` at your own copy under `data/`.

## Disclaimer

This is personal research for learning and idea generation. Nothing here is investment advice.
