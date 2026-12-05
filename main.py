import MetaTrader5 as mt5
import requests
import json
# URL Webhook របស់គេហទំព័រអ្នក
WEBHOOK_URL = "https://ksnr.onrender.com"
def send_signal(data):
    try:
        response = requests.post(WEBHOOK_URL, json=data)
        if response.status_code == 200:
            print("បានផ្ញើសញ្ញាជោគជ័យ")
        else:
            print(f"បរាជ័យក្នុងការផ្ញើ៖ {response.status_code}")
    except Exception as e:
        print(f"ការតភ្ជាប់មានបញ្ហា៖ {e}")

if not mt5.initialize():
    print("ចាប់ផ្តើម MT5 មិនបានជោគជ័យទេ")
    quit()

symbol = "XAUUSD"
symbol_info = mt5.symbol_info(symbol)
if symbol_info is None:
    print(symbol, "មិនមានក្នុង MT5 ទេ")
    mt5.shutdown()
    quit()

if not mt5.symbol_select(symbol, True):
    print("ជ្រើសរើសនិមិត្តសញ្ញាមិនបានទេ")
    mt5.shutdown()
    quit()

while True:
    tick = mt5.symbol_info_tick(symbol)
    if tick is not None:
        data = {
            "symbol": symbol,
            "bid": tick.bid,
            "ask": tick.ask,
            "time": tick.time
        }
        send_signal(data)
    mt5.sleep(1000)
