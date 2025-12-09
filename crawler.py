import time
import csv
from typing import List, Dict
import requests
from bs4 import BeautifulSoup


HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; BrunaCrawler/1.0; +https://github.com/your-user)"
}


def fetch_html(url: str) -> str:
    print(f"Baixando: {url}")
    resp = requests.get(url, headers=HEADERS, timeout=20)
    resp.raise_for_status()
    return resp.text


def parse_products(html: str) -> List[Dict]:
    soup = BeautifulSoup(html, "html.parser")
    products = []

    cards = soup.select("[data-testid='product-card']")
    for card in cards:
        name_el = card.select_one("[data-testid='product-name']")
        price_el = card.select_one("[data-testid='product-price']")
        link_el = card.find("a", href=True)

        if not (name_el and price_el and link_el):
            continue

        products.append(
            {
                "name": name_el.get_text(strip=True),
                "price": price_el.get_text(strip=True),
                "url": link_el["href"],
            }
        )

    return products


def save_to_csv(products: List[Dict], filename: str = "products.csv") -> None:
    if not products:
        print("Nenhum produto encontrado, nada a salvar.")
        return

    keys = products[0].keys()
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(products)

    print(f"Salvo {len(products)} produtos em {filename}")


def main():
    # Exemplo com uma URL genérica de busca (troque pela URL real desejada)
    base_url = "https://www.kabum.com.br/busca/placa-de-video"

    html = fetch_html(base_url)
    products = parse_products(html)
    save_to_csv(products)

    print("Concluído com sucesso.")


if __name__ == "__main__":
    main()
