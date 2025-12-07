# apps/notificaciones/ws.py
from channels.generic.websocket import AsyncJsonWebsocketConsumer
from urllib.parse import parse_qs

class NotifConsumer(AsyncJsonWebsocketConsumer):
    async def connect(self):
        qs = parse_qs(self.scope["query_string"].decode())
        uid = (qs.get("uid") or [None])[0]
        print(f"DEBUG: WebSocket connect attempt. UID: {uid}") # DEBUG LOG
        if not uid:
            print("DEBUG: WebSocket connection rejected (No UID)") # DEBUG LOG
            await self.close(); return
        self.group = f"user-{uid}"
        await self.channel_layer.group_add(self.group, self.channel_name)
        await self.accept()
        print(f"DEBUG: WebSocket connected to group {self.group}") # DEBUG LOG

    async def disconnect(self, code):
        if hasattr(self, "group"):
            print(f"DEBUG: WebSocket disconnected from group {self.group}") # DEBUG LOG
            await self.channel_layer.group_discard(self.group, self.channel_name)

    async def push(self, event):
        print(f"DEBUG: WebSocket pushing event to {self.group}: {event}") # DEBUG LOG
        await self.send_json(event["data"])
