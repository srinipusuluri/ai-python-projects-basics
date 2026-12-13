# 01 · QR Code Generator

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/srinipusuluri/ai-python-projects-basics/blob/main/01-qr-code-generator/notebook.ipynb)

Turn a web address or a short message into a QR code that a phone camera can scan.

Part of the **AI Python Projects - Basics** series (1 of 25).
Live portal: https://srinipusuluri.github.io/ai-python-projects-basics/

| | |
|---|---|
| **Student input** | Text or URL |
| **Program output** | A PNG image containing the QR code. |
| **Libraries** | qrcode[pil] |

## What you will learn
- Collect text from a user with input().
- Pass data to an imported library.
- Create and save an image file.

## Run it locally
```bash
pip install -r requirements.txt
python main.py
```

## Run it in Google Colab
Click the badge above - the notebook opens ready to run.

## Hint
qrcode.make() and save() are imported-library features; input() and print() are built in.
