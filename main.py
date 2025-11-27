import asyncio
import websockets
from model import process_pose
async def handle_client(websocket):
    print("Conectado")

    async for message in websocket:
        print(f"Recebi algo! Tamanho: {len(message)} bytes")
        poses = process_pose(message)
        await websocket.send(poses)

async def main():
    print("Servidor WebSocket iniciando na porta 8765...")
    async with websockets.serve(handle_client, "0.0.0.0", 8765):
        await asyncio.Future()  # Roda para sempre

if __name__ == "__main__":
    asyncio.run(main())