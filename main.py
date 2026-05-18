import requests
from bs4 import BeautifulSoup


def get_nbu_rates():
    url = "https://bank.gov.ua/ua/markets/exchangerates"
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code != 200:
            return None
    except requests.RequestException:
        return None

    soup = BeautifulSoup(response.text, "html.parser")
    table = soup.find("table", id="exchangeRates") or soup.find("table")
    if not table:
        return None

    rates_data = []
    rows = table.find("tbody").find_all("tr") if table.find("tbody") else table.find_all("tr")

    for row in rows:
        cols = row.find_all("td")
        if len(cols) >= 5:
            dig_code = cols[0].text.strip()
            lit_code = cols[1].text.strip()
            name = cols[3].text.strip()
            rate = cols[4].text.strip()

            if dig_code.isdigit():
                rates_data.append({
                    "dig": dig_code,
                    "lit": lit_code,
                    "name": name,
                    "rate": rate
                })
    return rates_data


if __name__ == "__main__":
    # Просто проверяем, что данные парсятся в массив
    print(get_nbu_rates())