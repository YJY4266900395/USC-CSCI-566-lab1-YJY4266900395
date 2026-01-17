import requests

URL = "https://www.cnbc.com/world/?region=world"
OUT_PATH = "../data/raw_data/web_data.html"


def main():
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    response = requests.get(URL, headers=headers, timeout=30)
    response.raise_for_status()

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(response.text)

    print("HTML saved to:", OUT_PATH)


if __name__ == "__main__":
    main()
