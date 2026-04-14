# 🔍 Semantic Search using Endee

## 📌 Overview
This project implements a semantic search system that retrieves results based on meaning rather than exact keyword matching.

## 🚀 Features
- Meaning-based search using embeddings
- Fast similarity matching
- Simple CLI interface

## 🧠 Tech Stack
- Python
- Sentence Transformers
- NumPy
- Endee (Vector Database concept)

## ⚙️ How It Works
1. Convert text into embeddings
2. Store embeddings
3. Compare query embedding with stored data
4. Return most similar results

## 📂 Project Structure
semantic-search/
│── app.py  
│── requirements.txt  
│── README.md  

## ▶️ How to Run
```bash
pip install -r requirements.txt
python app.py