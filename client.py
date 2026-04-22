from binance.client import Client

API_KEY = "your_api_key_here"
SECRET_KEY = "your_secret_key_here"

binance_client = Client(API_KEY, SECRET_KEY)

binance_client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"