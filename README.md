# TP Agent RAG - Recherche et G‚n‚ration Augment‚e 
 
## ?? Description 
Ce projet impl‚mente deux types d'agents RAG (Retrieval-Augmented Generation) : 
1. **Agent RAG sur PDF** : Recherche d'informations dans un manuel employ‚ 
2. **Agent SQL** : Interrogation d'une base de donn‚es en langage naturel 
 
## ??? Technologies utilis‚es 
- LangChain 
- Ollama (llama3.2:3b) 
- Sentence-Transformers 
- SQLite 
 
## ?? Installation 
### 1. Installer Ollama 
```bash 
ollama pull llama3.2:3b 
``` 
 
### 2. Installer les d‚pendances 
```bash 
pip install -r requirements.txt 
``` 
 
## ?? Ex‚cution 
### Agent SQL 
```bash 
python rag_sql.py 
``` 
 
### Agent RAG PDF 
```bash 
python rag_pdf.py 
``` 
 
## ?? R‚sultats 
### Base de donn‚es Chinook 
![R‚sultat SQL](screenshots/etape3_sql_result.png) 
 
### Employee Handbook 
![R‚sultat PDF](screenshots/etape4_pdf_result.png) 
 
## ?? Auteur 
MERIEM YAFIR - [6/03/2026] 
