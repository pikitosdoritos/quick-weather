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

cities = list(catalog.keys())

def show_catalog():
    print("==" * 80)
    print("Weather in Ukraine")
    for i, city in enumerate(catalog.keys(), start=1):
        print(f"{i}. {city}")
        
def show_weather(selected_city):    
    if 1 <= selected_city <= len(cities):
        city = cities[selected_city - 1]
        url = catalog[city]
        
        response = requests.get(url)
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        min_temp = soup.find("p", string="мін.").find_next("p").text
        max_temp = soup.find("p", string="макс.").find_next("p").text
        
        day = soup.find("span", class_="xM6dxfW4").text
        date = soup.find("span", class_="RSWdP9mW").text
        month = soup.find("span", class_="yQxWb1P4").text
        
        condition = soup.find("div", attrs={"aria-label": True})["aria-label"]
            
        print("==" * 80)
        print(f"Weather in {city}")
        print(f"{day.capitalize()} {date} {month}")
        print(f"Min temperature: {min_temp}")
        print(f"Max temperature: {max_temp}")
        print(f"Condition: {condition}")

    else:
        print("Invalid choice")
        
show_catalog()

selected_city = int(input("Choose city: "))

show_weather(selected_city)