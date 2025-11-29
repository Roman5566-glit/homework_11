# ЧАСТИНА 1
import requests

country_name = input('Enter country name: ')

url = f"https://restcountries.com/v3.1/name/{country_name}"
response = requests.get(url)

if response.status_code != 200:
    print("Country not found.")
    exit()

data = response.json()[0]

official_name = data['name']['official']
capital = data['capital'][0] if 'capital' in data else 'N/A'
flag = data['flag']
population = data['population']
lat, lng = data['latlng']

# mold population
population_formatted = f'{population:,}'.replace(',', ' ')

print("\n*** ІНФОРМАЦІЯ ПРО КРАЇНУ ***")
print(f"Офіційна назва: {official_name}")
print(f"Столиця: {capital}")
print(f"Прапор: {flag}")
print(f"Населення: {population_formatted} осіб\n")
print(
    f"Географічне положення: {official_name} "
    f"розташована приблизно на широті {lat} та довготі {lng}."
)

# ЧАСТИНА 2

# Факт про котів
cat_fact_url = "https://catfact.ninja/fact"
cat_fact = requests.get(cat_fact_url).json()["fact"]

# Надихаюча цитата
quote_url = "https://zenquotes.io/api/random"
quote_data = requests.get(quote_url).json()[0]
quote_text = quote_data["q"]
quote_author = quote_data["a"]

print("\n*** ДОДАТКОВІ ФАКТИ ***")
print(f"Факт про котів: {cat_fact}")
print(f"Цитата: «{quote_text}» — {quote_author}")
