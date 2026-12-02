import requests
from bs4 import BeautifulSoup
import time

# 設定股票代號
stock = ["1101", "2330", "1102"]

# 逐一查詢股票
for stockid in stock:

    url = f"https://tw.stock.yahoo.com/quote/{stockid}.TW"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    r = requests.get(url, headers=headers, timeout=30)
    r.raise_for_status()

    soup = BeautifulSoup(r.text, "html.parser")

    price = soup.find("span", class_="Fz(32px)")

    if price is None:
        raise RuntimeError(f"股票 {stockid} 無法取得股價")

    message = f"股票 {stockid} 最新股價：{price.get_text(strip=True)} 元"

    print(message)

    time.sleep(3)
