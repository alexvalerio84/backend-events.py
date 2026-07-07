import asyncio

class SignalHub:
    def __init__(self):
        self.clients = set()

    async def connect(self, websocket):
        await websocket.accept()
        self.clients.add(websocket)

    def disconnect(self, websocket):
        self.clients.discard(websocket)

    async def send_signal(self, signal):
        disconnected = []

        for client in self.clients:
            try:
                await client.send_json(signal)
            except Exception:
                disconnected.append(client)

        for client in disconnected:
            self.disconnect(client)

hub = SignalHub()
