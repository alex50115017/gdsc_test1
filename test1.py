import requests
from bs4 import BeautifulSoup
import os
from datetime import datetime, timezone, timedelta

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

stocks = {
    "0050": "元大台灣50"
}

now = datetime.now(timezone(timedelta(hours=8)))

message = "📈 0050 股價自動回報\n"
message += now.strftime("%Y/%m/%d %H:%M") + "\n\n"

for stockid, name in stocks.items():

    url = f"https://tw.stock.yahoo.com/quote/{stockid}.TW"
    headers = {"User-Agent": "Mozilla/5.0"}

    r = requests.get(url, headers=headers, timeout=30)
    r.raise_for_status()

    soup = BeautifulSoup(r.text, "html.parser")
    price = soup.find("span", class_="Fz(32px)")

    if price is None:
        raise RuntimeError(f"無法取得 {stockid} 股價")

    value = price.get_text(strip=True)
    message += f"{name}（{stockid}）：{value} 元\n"

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

try:
    response = requests.post(
        url,
        data={"chat_id": CHAT_ID, "text": message},
        timeout=30
    )
except requests.RequestException:
    raise SystemExit("Telegram 連線失敗")

if response.status_code != 200:
    raise SystemExit(f"Telegram 傳送失敗：{response.status_code}")

print(message)
print("Telegram 通知傳送成功")
