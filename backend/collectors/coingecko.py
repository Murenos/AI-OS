import httpx


class CoinGeckoCollector:

    BASE_URL = "https://api.coingecko.com/api/v3"

    def get_btc_price(self):

        response = httpx.get(
            f"{self.BASE_URL}/simple/price",
            params={
                "ids": "bitcoin",
                "vs_currencies": "usd"
            }
        )

        data = response.json()

        return data["bitcoin"]["usd"]


if __name__ == "__main__":

    collector = CoinGeckoCollector()

    price = collector.get_btc_price()

    print(f"BTC Price : ${price}")