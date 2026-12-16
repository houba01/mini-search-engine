# Mini Search Engine for Text Files

**Topic Code:** SE307-55

## 1. Members

| Name        | Student Number | GitHub Username |
| ----------- | -------------- | --------------- |
| Rihab Kacem | 260201601      | houba01         |

## 2. Project Description

A Python-based mini search engine that searches text files using four methods: Keyword Search, Semantic Search, Hybrid Search, and Phrase Search.

## 3. Installation and Run Instructions

Clone the repository:

```bash
git clone https://github.com/houba01/mini-search-engine.git
cd mini-search-engine
```

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Python application:

```bash
python main.py
```

Run the backend:

```bash
uvicorn src.api:app --reload
```

Run the frontend in another terminal:

```bash
cd frontend
npm install
npm run dev
```

## 4. Data Sources

The project uses five text files stored in the `documents/` directory:

- python.txt
- databases.txt
- artificial_intelligence.txt
- machine_learning.txt
- computer_networks.txt

## 5. Folder Structure

```text
mini-search-engine/
├── documents/
├── src/
├── tests/
├── frontend/
├── main.py
├── evaluate.py
├── requirements.txt
└── README.md

## 6. Individual Contributions

I designed and implemented the Python search engine,
including keyword, semantic, hybrid and phrase search,
document ranking, snippets, evaluation, unit tests,
FastAPI backend and React frontend.

## 7.Presentation Video