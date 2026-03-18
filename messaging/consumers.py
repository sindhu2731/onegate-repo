import json
from channels.generic.websocket import AsyncWebsocketConsumer

class ChatConsumer(AsyncWebsocketConsumer):
    """
    WebSocket consumer for real-time E2E encrypted messaging.
    Replaces the `ws` WebSocketServer in the Node.js backend.
    """

    async def connect(self):
        user = self.scope.get("user")
        if not user or not user.is_authenticated:
            await self.close()
            return

        self.user_id = str(user.id)
        self.group_name = f"user_{self.user_id}"

        # Join user's personal channel group
        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, code):
        if hasattr(self, 'group_name'):
            await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def receive(self, text_data=None, bytes_data=None):
        """Handle incoming WebSocket messages from the client."""
        try:
            data = json.loads(text_data)
            msg_type = data.get("type")

            if msg_type == "PING":
                await self.send(text_data=json.dumps({"type": "PONG"}))

            # Add more message type handlers here as migration progresses

        except Exception as e:
            await self.send(text_data=json.dumps({"type": "ERROR", "error": str(e)}))

    async def chat_message(self, event):
        """Relay group messages to client."""
        await self.send(text_data=json.dumps(event["message"]))
