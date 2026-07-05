import requests 
from bs4 import BeautifulSoup
from database import get_connection
from psycopg2.extras import DictCursor
from tabulate import tabulate
from google import genai
from dotenv import load_dotenv
import os
import time

connection = get_connection()
cursor = connection.cursor(cursor_factory=DictCursor)

load_dotenv("api_keys.env")
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def searching_ai(ai_request):
    cursor.execute("TRUNCATE TABLE ai RESTART IDENTITY")
    connection.commit()  

    cursor.execute("SELECT * FROM books")
    result = cursor.fetchall()
    
    for book in result:
        try:
            response = client.models.generate_content(
    model = "gemini-3.1-flash-lite",
    contents = f"Запрос пользователя: {ai_request}\nАннотация книги: {book['annotation']}\nОтветь только одним словом 'Да' или 'Нет': подходит ли эта книга под запрос? Оценивай очень критично")    
            print(f"Ответ ИИ: {response.text}")

            if response.text.strip() =="Да":
                cursor.execute("INSERT INTO ai(title, anno) VALUES(%s, %s)", (book["title"], book["annotation"]))
                connection.commit()
                time.sleep(5)
        except:
            break
    show_ai()
                                                                            
def show_ai():
    cursor.execute("SELECT * FROM ai")      
    result1 = cursor.fetchall()
    print(tabulate(result1, headers="keys", tablefmt="fancy_grid" ))


