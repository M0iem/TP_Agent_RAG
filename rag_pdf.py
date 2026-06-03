import sqlite3
from ollama import chat
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore

# 1. Charger et segmenter le PDF
loader = PyPDFLoader("acmecorp-employee-handbook (1).pdf")
data = loader.load()
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
all_splits = text_splitter.split_documents(data)

# 2. Créer les embeddings et la base vectorielle
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vector_store = InMemoryVectorStore(embeddings)
vector_store.add_documents(documents=all_splits)

# 3. Fonction de recherche
def search_handbook(query):
    results = vector_store.similarity_search(query, k=3)
    return "\n\n".join([doc.page_content for doc in results])

# 4. Agent RAG
def ask_handbook(question):
    context = search_handbook(question)
    prompt = f"""Based on this employee handbook excerpt:
{context}

Answer: {question}"""
    
    response = chat(model='llama3.2:3b', messages=[{'role': 'user', 'content': prompt}])
    return response['message']['content']

# 5. Tester
question = "How many days of vacation does an employee get in their first year?"
print(ask_handbook(question))