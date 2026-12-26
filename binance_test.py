
import os
from binance.client import Client

api_key = os.getenv("BINANCE_API_KEY")
api_secret = os.getenv("BINANCE_API_SECRET")

def test_connection():
    if not api_key or not api_secret:
        print("ERROR: API credentials missing.")
        return

    try:
        client = Client(
            api_key,
            api_secret,
            testnet=True
        )

        account = client.get_account()

        print("RAY CONNECTED SUCCESSFULLY!")
        print("Binance Spot Testnet: ONLINE")
        print("Trading permission:", account["canTrade"])
        print("REAL TRADING: DISABLED")

    except Exception as error:
        print("Connection failed:", str(error))

if __name__ == "__main__":
    test_connection()
