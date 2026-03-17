import requests
from bs4 import BeautifulSoup
import pandas as pd

print('Request: ')
response = requests.get("https://finance.yahoo.com/quote/GC%3DF/")
print(response.text[:600])

print('Beautifulsoup: ')
soup = BeautifulSoup(response.text, features='html.parser')
print(soup.prettify()[:1000])

print('Pandas: ')
url_dados = pandas.read_html('https://finance.yahoo.com/quote/GC%3F')
print(url_dados[0].head(10))