# 25 · Website Data Extractor

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/srinipusuluri/ai-python-projects-basics/blob/main/25-website-data-extractor/notebook.ipynb)

Read a public webpage and extract its title and a sample of its links.

Part of the **AI Python Projects - Basics** series (25 of 25).
Live portal: https://srinipusuluri.github.io/ai-python-projects-basics/

| | |
|---|---|
| **Student input** | A public webpage URL. |
| **Program output** | Page title and up to ten links. |
| **Libraries** | requests, beautifulsoup4 |

## What you will learn
- Request a public webpage.
- Parse HTML using BeautifulSoup.
- Extract page title and links while respecting site rules.

## Run it locally
```bash
pip install -r requirements.txt
python main.py
```

## Run it in Google Colab
Click the badge above - the notebook opens ready to run.

## Hint
requests and BeautifulSoup are external libraries; find_all() and get_text() are library methods. Respect website terms and robots rules.
