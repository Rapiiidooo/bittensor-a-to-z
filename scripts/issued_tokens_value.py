"""Dollar value of all subnet tokens issued to participants in a period.

The source of the first figure in the preface. For each UTC day: 7,200 blocks
x 1 new token per block per subnet x the sum of all subnets' token prices in
TAO x TAO's closing price in dollars. Prices come from Taostats.

    TAOSTATS_API_KEY=... python3 scripts/issued_tokens_value.py 2026-01-01 2026-12-15

A newly opened subnet can trade for a moment at an absurd price. On a day whose
sum is more than 35% above both neighbours, the neighbours' average is used,
and the day is printed.
"""
import datetime as dt
import json
import os
import sys
import time
import urllib.request

DAY = 86400


def read(path: str) -> list:
    rows, page = [], 1
    while page:
        request = urllib.request.Request(
            f"https://api.taostats.io/v1{path}&limit=200&page={page}",
            headers={"Authorization": os.environ["TAOSTATS_API_KEY"], "User-Agent": "python-script"})
        with urllib.request.urlopen(request, timeout=60) as answer:
            data = json.load(answer)
        rows += data["data"]
        page = data["pagination"]["next_page"]
        time.sleep(13)  # the API allows a few calls a minute
    return rows


def main() -> None:
    first, last = (dt.date.fromisoformat(day) for day in sys.argv[1:3])
    start = int(dt.datetime(first.year, first.month, first.day, tzinfo=dt.timezone.utc).timestamp())
    days = [(first + dt.timedelta(n)).isoformat() for n in range((last - first).days + 1)]
    end = start + len(days) * DAY
    prices = {row["timestamp"][:10]: float(row["price"]) for row in read(
        f"/subnets/pools/total-price/history?frequency=by_day&timestamp_start={start}&timestamp_end={end - 1}")}
    dollars = {row["timestamp"][:10]: float(row["close"]) for row in read(
        f"/price/ohlc?asset=TAO&period=1d&timestamp_start={start}&timestamp_end={end}")}

    missing = [day for day in days if day not in prices or day not in dollars]
    if missing:
        sys.exit(f"No price for {', '.join(missing)}")
    used = dict(prices)
    for before, day, after in zip(days, days[1:], days[2:]):
        if prices[day] > 1.35 * max(prices[before], prices[after]):
            used[day] = (prices[before] + prices[after]) / 2
            print(f"{day}: spike, {prices[day]:.3f} TAO replaced by {used[day]:.3f}")
    total = sum(7200 * used[day] * dollars[day] for day in days)
    print(f"{first} to {last}, {len(days)} days: ${total / 1e6:,.1f} million")


if __name__ == "__main__":
    main()
