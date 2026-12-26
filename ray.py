
# RAY - AI CRYPTO TRADING BOT
# Initial development version

import time
from datetime import datetime

BOT_NAME = "RAY"
MODE = "BINANCE_TESTNET"

def start_ray():
    print("=" * 35)
    print("       RAY AI TRADER")
    print("=" * 35)
    print("System:", BOT_NAME)
    print("Mode:", MODE)
    print("Status: Initialising...")
    print("Time:", datetime.now())
    print("Trading: DISABLED")
    print("Safety: TESTNET ONLY")
    print("=" * 35)
    print("Ray is ready for development!")

if __name__ == "__main__":
    start_ray()
