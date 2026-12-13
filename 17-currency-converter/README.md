# 17 · Currency Converter

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/srinipusuluri/ai-python-projects-basics/blob/main/17-currency-converter/notebook.ipynb)

Convert an amount from one currency to another using an online exchange-rate feed.

Part of the **AI Python Projects - Basics** series (17 of 25).
Live portal: https://srinipusuluri.github.io/ai-python-projects-basics/

| | |
|---|---|
| **Student input** | Base currency, target currency and amount. |
| **Program output** | Converted amount and currency code. |
| **Libraries** | requests |

## What you will learn
- Read currency codes and an amount.
- Fetch JSON exchange-rate data.
- Use a rate to calculate a converted amount.

## Run it locally
```bash
pip install -r requirements.txt
python main.py
```

## Run it in Google Colab
Click the badge above - the notebook opens ready to run.

## Hint
requests is external; get() and json() are library methods; float() is built in. Rates are indicative.
