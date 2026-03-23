import requests
from bs4 import BeautifulSoup

session = requests.Session()
payload = {
    "username" : "admin",
    "password" : "admin",
}

response = session.post('https://quotes.toscrape.com/login', data=payload)

if response.status_code == 200:
    print('Login berhasil!')
else: 
    print('Login gagal')