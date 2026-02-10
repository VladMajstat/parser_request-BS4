"""
Script for parsing basic information
"""
from load_django import *
from parser_app.models import Tool
import requests
from bs4 import BeautifulSoup
import re
from pprint import pprint


def _norm_text(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace("\xa0", " ")).strip()


def extract_specs(root):
    out = {}
    for item in root.select("div.br-pr-chr-item"):
        rows = item.find("h3")
        rows = rows.find_next_sibling() if rows else item

        for row in rows.select("div"):
            parts = row.find_all(["span", "div"], recursive=False)
            if len(parts) < 2:
                continue

            key = parts[0].get_text(strip=True)
            container = parts[1]

            items = [
                t.get_text(strip=True)
                for t in container.find_all(["a", "span", "div"])
                if t.get_text(strip=True)
            ]
            raw = ", ".join(items) if items else container.get_text(strip=True)
            value = _norm_text(raw)

            if key and value:
                out[key] = value

    return out


headers = {
    "User-Agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:126.0) Gecko/20100101 Firefox/126.0",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8",
    "Referer": "https://www.google.com/",
    "Connection": "keep-alive",
    "Cache-Control": "no-cache",
    "Pragma": "no-cache",
    "Upgrade-Insecure-Requests": "1",
    "DNT": "1",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "same-origin",
    "Sec-Fetch-User": "?1",
    "TE": "Trailers",
}

URL = "https://brain.com.ua/ukr/Mobilniy_telefon_Apple_iPhone_16_Pro_Max_256GB_Black_Titanium-p1145443.html"

product = {}

response = requests.get(URL, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

try:
    product["name"] = soup.find("h1", attrs={"class": "desktop-only-title"}).get_text(strip=True)
except AttributeError:
    product["name"] = None

# sale price (only when discount exists)
try:
    product["sale_price"] = soup.select_one("span.red-price").get_text(strip=True)
except AttributeError:
    product["sale_price"] = None

# regular price: try discount-layout class, then fallback to no-discount class
try:
    product["price"] = soup.select_one("div.br-pr-op").get_text(strip=True)[:-1]
except AttributeError:
    try:
        product["price"] = soup.select_one("div.br-pr-np").get_text(strip=True)[:-1]
    except AttributeError:
        product["price"] = None

product["img_url"] = [img.get("src") for img in soup.find_all("img", attrs={"class": "br-main-img"})]

try:
    a = soup.find("a", attrs={"class": "scroll-to-element brackets-reviews"})
    match = re.search(r"\((\d+)\)", a.get_text(strip=True))
    product["reviews_count"] = int(match.group(1)) if match else None
except AttributeError:
    product["reviews_count"] = None

product["specs"] = extract_specs(soup)
product["manufacturer"] = product["specs"].get("Виробник", None)
product["color"] = product["specs"].get("Колір", None)
product["memory"] = product["specs"].get("Вбудована пам'ять", None)
product["sku"] = product["specs"].get("Штрихкод", None)
product["diagonal"] = product["specs"].get("Діагональ екрану", None)
product["resolution"] = product["specs"].get("Роздільна здатність екрану", None)

pprint(product)

Tool.objects.get_or_create(**product)
