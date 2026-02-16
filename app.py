from fastapi import FastAPI
import requests

app = FastAPI()

@app.get("/")
async def root():
    return {"status": "Crypto Tracker API is running"}

@app.get("/price/{coin}")
async def get_price(coin: str):
    """Получение цены криптовалюты через внешний API"""
    try:
        url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin}&vs_currencies=usd"
        response = requests.get(url).json()
        return {coin: response[coin]['usd']}
    except Exception:
        return {"error": "Coin not found or API limit reached"}

# Логика для интеграции с Telegram Mini Apps (TMA)
@app.get("/config")
async def get_tma_config():
    return {
        "theme": "dark",
        "version": "1.0.0",
        "features": ["charts", "alerts"]
    }from fastapi import FastAPI
import requests

app = FastAPI()

@app.get("/")
async def root():
    return {"status": "Crypto Tracker API is running"}

@app.get("/price/{coin}")
async def get_price(coin: str):
    """Получение цены криптовалюты через внешний API"""
    try:
        url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin}&vs_currencies=usd"
        response = requests.get(url).json()
        return {coin: response[coin]['usd']}
    except Exception:
        return {"error": "Coin not found or API limit reached"}

# Логика для интеграции с Telegram Mini Apps (TMA)
@app.get("/config")
async def get_tma_config():
    return {
        "theme": "dark",
        "version": "1.0.0",
        "features": ["charts", "alerts"]
    }
