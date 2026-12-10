
from config import (
    MYSQL_HOST,
    MYSQL_PORT,
    MYSQL_USER,
    MYSQL_PASSWORD,
    MYSQL_DATABASE,
    GROQ_API_KEY,
    GROQ_MODEL,
    OLLAMA_BASE_URL,
    OLLAMA_EMBEDDING_MODEL
)

import mysql.connector

from langchain_groq import ChatGroq

from langchain_ollama import OllamaEmbeddings


# --------------------------------
# 1. Test MySQL
# --------------------------------

def test_mysql():

    connection = None

    try:

        connection = mysql.connector.connect(
            host=MYSQL_HOST,
            port=MYSQL_PORT,
            user=MYSQL_USER,
            password=MYSQL_PASSWORD,
            database=MYSQL_DATABASE
        )

        cursor = connection.cursor()

        cursor.execute("SELECT DATABASE()")

        result = cursor.fetchone()

        print("\nMYSQL CONNECTED SUCCESSFULLY!")

        print("Database:", result[0])

        cursor.close()

    except Exception as e:

        print("\nMYSQL CONNECTION FAILED!")
        print(e)

    finally:

        if connection and connection.is_connected():
            connection.close()


# --------------------------------
# 2. Test Groq LLM
# --------------------------------

def test_groq():

    try:

        llm = ChatGroq(
            model=GROQ_MODEL,
            api_key=GROQ_API_KEY,
            temperature=0
        )

        response = llm.invoke(
            "Explain Employee Assistant in one sentence."
        )

        print("\nGROQ CONNECTED SUCCESSFULLY!")

        print("Model:", GROQ_MODEL)

        print("Response:", response.content)

    except Exception as e:

        print("\nGROQ CONNECTION FAILED!")
        print(e)


# --------------------------------
# 3. Test Embedding Model
# --------------------------------

def test_embeddings():

    try:

        embeddings = OllamaEmbeddings(
            model=OLLAMA_EMBEDDING_MODEL,
            base_url=OLLAMA_BASE_URL
        )

        vector = embeddings.embed_query(
            "Employee leave policy"
        )

        print("\nEMBEDDING MODEL WORKING!")

        print("Model:", OLLAMA_EMBEDDING_MODEL)

        print("Vector dimensions:", len(vector))

        print("First five values:", vector[:5])

    except Exception as e:

        print("\nEMBEDDING TEST FAILED!")
        print(e)


# --------------------------------
# Main program
# --------------------------------

if __name__ == "__main__":

    test_mysql()

    test_groq()

    test_embeddings()
