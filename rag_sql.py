# Partie 2: Agent SQL avec Chinook.db 
from langchain_community.utilities import SQLDatabase
from langchain.tools import tool
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langchain_ollama import ChatOllama

# 1. Connexion à la base
db = SQLDatabase.from_uri("sqlite:///Chinook.db")
print("Connecté à Chinook.db")

# 2. Vérifier les tables
print("Tables disponibles:", db.get_usable_table_names())

# 3. Créer le tool SQL
@tool
def sql_query(query: str) -> str:
    """Obtain information from the database using SQL queries"""
    try:
        print(f"Exécution: {query}")
        result = db.run(query)
        return result
    except Exception as e:
        return f"Erreur: {e}"

# 4. Tester le tool
test = sql_query.invoke("SELECT * FROM Artist LIMIT 5")
print("Test SQL:", test)

# 5. Créer l'agent
model = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

system_prompt = """You are a SQL expert.

Rules:
- Only use sql_query tool
- The sql_query tool takes a SQL query as input and returns the result of the query
- Only use available columns
- If information does not exist, say so
- Do not guess
- You have to return the results in a human readable format, do not return raw SQL results or a sql query

Database schema:
Table Artist:
- ArtistId (INTEGER)
- Name (TEXT)"""

agent = create_agent(
    model=model,
    tools=[sql_query],
    system_prompt=system_prompt
)

# 6. Interroger l'agent
questions = [
    "Give me the first 5 artists in the database",
    "How many artists are in the database?",
    "List artists whose name starts with 'A'"
]

for question in questions:
    print(f"\n\nQuestion: {question}")
    response = agent.invoke({"messages": [HumanMessage(content=question)]})
    print("Réponse:", response['messages'][-1].content)
    print("-" * 50)