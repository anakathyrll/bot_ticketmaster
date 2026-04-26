import time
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
        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(URL, headers=headers)
        pagina = response.text.lower()

        if "agotado" in pagina:
            estado = "AGOTADO"
        elif "comprar" in pagina or "entradas" in pagina:
            estado = "DISPONIBLE"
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
