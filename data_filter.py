from bs4 import BeautifulSoup
import csv

HTML_PATH = "../data/raw_data/web_data.html"
MARKET_CSV = "../data/processed_data/market_data.csv"
NEWS_CSV = "../data/processed_data/news_data.csv"
CNBC_BASE = "https://www.cnbc.com"


def text_or_empty(node):
    return node.get_text(strip=True) if node else ""


def main():
    print("Filtering fields from web_data.html ...")

    with open(HTML_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    soup = BeautifulSoup(html, "html.parser")

    # -------- Market banner --------
    print("Extracting Market banner data ...")
    market_rows = []
    market_cards = soup.select(".MarketCard-container")

    for card in market_cards:
        symbol = text_or_empty(card.select_one(".MarketCard-symbol"))
        stock_pos = text_or_empty(card.select_one(".MarketCard-stockPosition"))
        change_pct = text_or_empty(card.select_one(".MarketCard-changePct"))

        if symbol or stock_pos or change_pct:
            market_rows.append([symbol, stock_pos, change_pct])

    if not market_rows:
        print("Warning: Market banner not found in static HTML. Writing placeholder row.")
        market_rows.append(["N/A", "N/A", "N/A"])

    with open(MARKET_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["marketCard_symbol", "marketCard_stockPosition", "marketCard_changePct"])
        writer.writerows(market_rows)

    print(f"Market data stored -> {MARKET_CSV} (rows: {len(market_rows)})")

    # -------- Latest News --------
    print("Extracting Latest News data ...")
    news_rows = []

    news_items = soup.select(".LatestNews-item") or soup.select(".LatestNews-container li")

    for item in news_items:
        ts = text_or_empty(item.select_one(".LatestNews-timestamp"))

        a = item.find("a", href=True)
        if not a:
            continue
        title = a.get_text(" ", strip=True)
        link = a["href"].strip()

        if link.startswith("/"):
            link = CNBC_BASE + link

        news_rows.append([ts, title, link])

    if not news_rows:
        print("Warning: Latest News items not found in static HTML.")

    with open(NEWS_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["LatestNews-timestamp", "title", "link"])
        writer.writerows(news_rows)

    print(f"News data stored -> {NEWS_CSV} (rows: {len(news_rows)})")
    print("CSV created successfully.")


if __name__ == "__main__":
    main()
