import requests
from bs4 import BeautifulSoup

url = 'https://www.olx.in/items/q-car-cover'
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0 Safari/537.36'
}

response = requests.get(url, headers=headers)
response.raise_for_status()

soup = BeautifulSoup(response.text, 'html.parser')

items = []
for item in soup.select('li.EIR5N > div > a'):
    title = item.select_one('span._2tW1I')
    price = item.select_one('span._89yzn')
    if title and price:
        items.append({'title': title.text.strip(), 'price': price.text.strip()})

with open('olx_car_cover_results.txt', 'w', encoding='utf-8') as f:
    for i, item in enumerate(items, 1):
        f.write(f"{i}. Title: {item['title']}\n")
        f.write(f"   Price: {item['price']}\n")
        f.write('-' * 40 + '\n')

print(f"Scraped {len(items)} items, saved to olx_car_cover_results.txt")