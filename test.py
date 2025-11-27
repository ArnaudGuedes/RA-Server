import asyncio
import time

import websockets
import cv2
async def test():
    uri = "ws://localhost:8765"
    async with websockets.connect(uri) as websocket:
        print("Conectado")

        image = cv2.imread("videos/imagemTeste1.jpg")
        image_resized = cv2.resize(image, (640, 480))
        succes, buffer = cv2.imencode('.jpg', image_resized, [cv2.IMWRITE_JPEG_QUALITY, 70])
        image_bytes = buffer.tobytes()

        start_time = time.time()

        await websocket.send(image_bytes)
        response = await websocket.recv()

        end_time = time.time()
        latency_ms = (end_time - start_time) * 1000

        print(f"Resposta do servidor: {response}")
        print(f"A Latência foi de {latency_ms} ")
asyncio.run(test())