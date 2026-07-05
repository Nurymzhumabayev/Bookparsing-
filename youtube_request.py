import requests 
from bs4 import BeautifulSoup
from database import get_connection
from psycopg2.extras import DictCursor
from tabulate import tabulate

connection = get_connection()
cursor = connection.cursor()

def parsing_book(genre_user, start_page, finish_page):  
   
    cursor.execute("TRUNCATE TABLE books RESTART IDENTITY")
    connection.commit()  
    for pages in range(start_page, finish_page + 1):
        site = requests.get(f"https://author.today/work/genre/{genre_user}?usingNeuralNetworks=any&eg=-&fnd=false&page={pages}")
        list_books = BeautifulSoup(site.text, "html.parser")
        books = list_books.find_all("div", class_ = "book-row")
        for i in books:
            title = i.find("div", class_ = "book-title").text.strip()
            genre = i.find("div", class_="book-genres").text
            annotation = i.find("div", class_="annotation rich-text-content").text
            url = i.find("a")
            link = url["href"]
    

            cursor.execute("INSERT INTO books(title, genres, annotation,url) VALUES(%s, %s, %s,%s)", (title,genre,annotation,link))
            connection.commit()



def show_tables():
    cursor.execute("SELECT * FROM books")
    result = cursor.fetchall()
    return tabulate(result, headers="keys", tablefmt="fancy_grid" )



