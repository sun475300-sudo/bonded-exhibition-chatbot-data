# Bonded Exhibition Hall Chatbot (old version)

[한국어](README.md) | **English**

> **The current version is [bonded-exhibition-chatbot](https://github.com/sun475300-sudo/bonded-exhibition-chatbot).** Go there to use or change the chatbot. This repository is kept as a record.

![This repository moved to bonded-exhibition-chatbot](docs/images/moved-en.svg)

## What did it do?

It answers questions about Korean **bonded exhibition halls**, citing the relevant customs law.

![How a bonded exhibition hall works](docs/images/bonded-hall-en.svg)

A bonded exhibition hall is a place where customs lets you **display foreign goods before paying import duties**.

![Screen of the old version](docs/images/chat.png)

Pick a common question on the left, or type your own at the bottom. Questions and answers are in Korean.

## Running the old version

You need Python. The automated checks use Python 3.10 and 3.11.

```bash
git clone https://github.com/sun475300-sudo/bonded-exhibition-chatbot-data.git
cd bonded-exhibition-chatbot-data
pip install -r requirements.txt
python web_server.py
```

Open `http://localhost:5000` in your browser. To get an answer without the web page:

```bash
python simulator.py -q "보세전시장이 무엇인가요?"
```

## Folders

| Folder | Contents |
|---|---|
| `src/` | Code that finds and builds answers |
| `data/` | Questions, answers and legal sources |
| `web/` | Browser pages |
| `tests/` | Automated tests |
| `docs/` | Guides and older documents, in Korean ([old README](docs/README_2026-12.md)) |

## Please note

Answers are for reference only and have no legal effect. The legal content here is no longer updated, so check with Korean customs before acting on it.
