import time

import pandas as pd 
import requests
from bs4 import BeautifulSoup
from transform import transform_data, transform_to_DataFrame
from store_to_db import store_to_postgre

HEADERS = {
    "User-Agent":(
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/96.0.4664.110 Safari/537.36"
    )
}

def fetching_content(url):
    session = requests.Session()
    response = session.get(url, headers=HEADERS)

    try:
        response.raise_for_status()
        return response.content
    except requests.exceptions.RequestException as e:
        print(f'Terjadi kesalahan ketika melakukan requests terhadap {url}: {e}')
        return None
    
def extrack_book_data(article):
    book_title = article.find('h3').text
    product_element = article.find('div', class_='product_price')
    price = product_element.find('p', class_='price_color').text
    availability_element = product_element.find('p', class_='instock availability')
    available = "Available" if availability_element else 'Not Available'

    rating_element = article.find('p', class_='star-rating')
    rating = rating_element['class'][1] if rating_element else "Rating not found"

    books = {
        'Title': book_title,
        'Price': price,
        'Availability': available,
        'Rating': rating
    }

    return books

def scrape_book(base_url, start_page=1, delay=2):
    data = []
    page_number = start_page

    while True:
        url = base_url.format(page_number)
        print(f"Scraping halaman: {url}")

        content = fetching_content(url)
        if content:
            soup = BeautifulSoup(content, "html.parser")
            articles_element = soup.find_all('article', class_='product_pod')
            for article in articles_element:
                book = extrack_book_data(article)
                data.append(book)

            next_button = soup.find('li', class_='next')
            if next_button:
                page_number += 1
                time.sleep(delay)
            else:
                break
        else:
            break

    return data


def main():
    BASE_URL = 'https://books.toscrape.com/catalogue/page-{}.html'
    all_books_data = scrape_book(BASE_URL)

    if all_books_data:
        try:
            DataFrame = transform_to_DataFrame(all_books_data)
            DataFrame = transform_data(DataFrame, 20000)

            db_url = 'mysql+pymysql://root:dean@localhost:3306/booksdb'
            store_to_postgre(DataFrame, db_url)

        except Exception as e:
            print(f'Terjadi kesalahan dalam proses : {e}')

    else:
        print('Tidak ada data yang ditemukan.')


if __name__ == '__main__':
    main()