import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import requests

# 🔑 TELEGRAM
TOKEN = "8703141589:AAF9qxgeCb9reosWvq15oDctdRyn4AyQKLw"
CHAT_ID = "8346126587"

URL = "https://www.ticketmaster.pe/event/bts-world-tour-arirang"

def enviar_mensaje(texto):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": texto})

print("🔎 Bot 24/7 activo...")

ultimo_estado = ""

while True:
    try:
        response = requests.get(URL)
        pagina = response.text.lower()

        if "sold out" in pagina or "agotado" in pagina:
          estado = "AGOTADO"
        elif "ticket" in pagina or "price" in pagina or "mapa" in pagina:
          estado = "POSIBLE_CAMBIO"
        else:
          estado = "SIN_CAMBIO"

        print("Estado:", estado)

        if estado != ultimo_estado:
            ultimo_estado = estado

            if estado == "DISPONIBLE":
                enviar_mensaje("🚨 ¡HAY ENTRADAS EN TICKETMASTER!")
        
        time.sleep(5)

    except:
        print("Error, reintentando...")
        time.sleep(10)