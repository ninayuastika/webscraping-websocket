import asyncio
import websockets
import json
import requests
from bs4 import BeautifulSoup

async def handler(websocket):
    print("Client terhubung 🔥")

    while True:
        try:
            # 🔥 WEB SCRAPING
            url = "https://www.detik.com"
            response = requests.get(url)
            soup = BeautifulSoup(response.text, "html.parser")

            data = []
            for item in soup.find_all("h2"):
                text = item.text.strip()
                if text:
                    data.append(text)

            data = data[:5]  # ambil 5 data saja

            # 🔥 KIRIM KE WEBSOCKET
            print("kirim data:", data)
            await websocket.send(json.dumps(data))

        except Exception as e:
            print("Error:", e)

        await asyncio.sleep(5)  # update tiap 5 detik

# 🔥 SERVER WEBSOCKET
async def main():
    async with websockets.serve(handler, "localhost", 9000):
        print("WebSocket jalan di ws://localhost:9000")
        await asyncio.Future()

asyncio.run(main())