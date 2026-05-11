import asyncio
import json
import websockets
import socket
import time

LOCAL_HOST = "127.0.0.1"
LOCAL_PORT = 9999
WS_URL = "wss://stream.binance.com:9443/ws/btcusdt@trade"
INTERVALO = 1

async def start_bridge():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((LOCAL_HOST, LOCAL_PORT))
    server_socket.listen(1)
    print(f"Esperando a Spark en el puerto {LOCAL_PORT}...")
    
    conn, addr = server_socket.accept()
    print("Conectado. Enviando datos cada 5 segundos.")

    last_price = None
    volumen_acumulado = 0.0
    proxima_entrega = time.time() + INTERVALO

    async with websockets.connect(WS_URL) as ws:
        while True:
            try:
                msg = await ws.recv()
                data = json.loads(msg)

                last_price = data['p'] # Último precio recibido
                volumen_acumulado += float(data['q'])

                if time.time() >= proxima_entrega:
                    if last_price:
                        message = f"{last_price}, {volumen_acumulado}\n"
                        conn.send(message.encode("utf-8"))

                        print(f"[{time.strftime('%H:%M:%S')}] Enviado -> Precio: {last_price} | Vol: {volumen_acumulado:.4f}")
                    
                    proxima_entrega = time.time() + INTERVALO
                    volumen_acumulado = 0.0

            except Exception as e:
                print(f"Error: {e}")
                break
    conn.close()

if __name__ == "__main__":
    asyncio.run(start_bridge())