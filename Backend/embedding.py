import psycopg2
import ollama 
import pgvector

def db_embedding(file_name):
    verses_list = []
    file_name = "BomJson.json"
    with open(file_name) as file:
        for line in file:
            verse = []
            if line == "\n":
                verses_list.append(verse)
            else:
                verse.append(line)
    return embeddings_list

def vectorize():
    print()

    
async def InsertQuery(connection, BomTxt):
    insert_statement = """INSERT INTO embedded_docs (verse_title, given_vector, doc_page) VALUES (%s, %s, %s)"""
    cursor = connection.cursor()
    cursor.execute("DROP TABLE IF EXISTS embedded_docs")
    cursor.execute("""
    CREATE TABLE embedded_docs (
        id SERIAL PRIMARY KEY,
        verse_title TEXT,
        given_vector FLOAT8[],
        doc_page TEXT
    )
""")