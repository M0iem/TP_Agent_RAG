import sqlite3
from ollama import chat

# 1. Connexion directe à la base SQLite
conn = sqlite3.connect('Chinook.db')
cursor = conn.cursor()

# 2. Fonction pour exécuter des requêtes SQL
def execute_sql(query):
    try:
        cursor.execute(query)
        results = cursor.fetchall()
        # Récupérer les noms des colonnes
        columns = [description[0] for description in cursor.description] if cursor.description else []
        
        # Formater les résultats
        if results:
            output = " | ".join(columns) + "\n"
            output += "-" * 50 + "\n"
            for row in results[:20]:  # Limiter à 20 lignes
                output += " | ".join(str(val) for val in row) + "\n"
            return output
        return "Aucun résultat trouvé."
    except Exception as e:
        return f"Erreur SQL: {e}"

# 3. Prompt système pour guider l'IA
system_prompt = """You are a SQL expert assistant.

Rules:
- Generate SQL queries based on user questions
- Return results in a readable format
- Don't guess if information doesn't exist
- Available table: Artist with columns: ArtistId (INTEGER), Name (TEXT)

Example:
User: "First 5 artists"
Assistant: "Here are the first 5 artists:
1. AC/DC
2. Accept
3. Aerosmith
4. Alanis Morissette
5. Alice In Chains"

Now answer the user's question in a helpful way."""

# 4. Fonction pour interroger l'IA
def ask_agent(question):
    print(f"\nQuestion: {question}")
    
    # Créer le prompt complet
    messages = [
        {'role': 'system', 'content': system_prompt},
        {'role': 'user', 'content': question}
    ]
    
    # Option 1: Demander à l'IA de générer la requête SQL
    sql_gen_prompt = f"Generate ONLY the SQL query for this request: {question}. Table: Artist (ArtistId, Name). Return just the SQL."
    response = chat(model='llama3.2:3b', messages=[
        {'role': 'user', 'content': sql_gen_prompt}
    ])
    
    sql_query = response['message']['content'].strip()
    print(f"SQL générée: {sql_query}")
    
    # Exécuter la requête
    results = execute_sql(sql_query)
    
    # Formater la réponse finale
    final_prompt = f"""Based on these results from the database:
{results}

Answer the user's question: {question}
Make it natural and human-readable."""
    
    final_response = chat(model='llama3.2:3b', messages=[
        {'role': 'user', 'content': final_prompt}
    ])
    
    return final_response['message']['content']

# 5. Tester avec des questions
if __name__ == "__main__":
    questions = [
        "Show me the first 5 artists",
        "How many artists are in the database?",
        "List artists starting with 'A'"
    ]
    
    for q in questions:
        answer = ask_agent(q)
        print(f"Réponse: {answer}\n")
        print("="*50)
    
    # Fermer la connexion
    conn.close()