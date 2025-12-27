import requests

URL = "https://fapi.binance.com/fapi/v1/premiumIndex"

def get_tokens(min_rate=0.002):
    r = requests.get(URL, timeout=10)
    r.raise_for_status()
    data = r.json()
    result = []

    for item in data:
        rate = float(item["lastFundingRate"])
        if abs(rate) >= min_rate:
            result.append((item["symbol"], rate * 100))

    result.sort(key=lambda x: abs(x[1]), reverse=True)
    return result
