from bs4 import BeautifulSoup
import requests

catalog = {
    "Kyiv": "https://sinoptik.ua/pohoda/kyiv",
    "Lviv": "https://sinoptik.ua/pohoda/lviv",
    "Kharkiv": "https://sinoptik.ua/pohoda/kharkiv",
    "Odessa": "https://sinoptik.ua/pohoda/odesa",
    "Dnipro": "https://sinoptik.ua/pohoda/dnipro",
    "Zhytomyr": "https://sinoptik.ua/pohoda/zhytomyr",
    "Uzhhorod": "https://sinoptik.ua/pohoda/uzhhorod",
}

i = 1

def show_catalog(i):
    print("==" * 80)
    print("Weather in Ukraine")
    for city in catalog.keys():
        print(f"{i}. {city}")
        i += 1

show_catalog(i)

selected_city = int(input("Choose city: "))
cities = list(catalog.keys())

if 1 <= selected_city <= len(cities):
    city = cities[selected_city - 1]
    url = catalog[city]
    response = requests.get(url)
    
    soup = BeautifulSoup(response.text, 'html.parser')
    
    print(soup)
else:
    print("Invalid choice")