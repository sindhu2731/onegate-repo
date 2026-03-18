import json
from channels.generic.websocket import AsyncWebsocketConsumer

class ChatConsumer(AsyncWebsocketConsumer):
    """
    WebSocket consumer for real-time E2E encrypted messaging and WebRTC.
    """

    async def connect(self):
        user = self.scope.get("user")
        if not user or not user.is_authenticated:
            # Reject the connection if not authenticated
            await self.close()
            return

        self.user_id = str(user.id)
        self.personal_group = f"user_{self.user_id}"

        # Join the user's personal channel group (for receiving direct events)
        await self.channel_layer.group_add(self.personal_group, self.channel_name)
        await self.accept()

    async def disconnect(self, code):
        if hasattr(self, 'personal_group'):
            await self.channel_layer.group_discard(self.personal_group, self.channel_name)
        
        # Broadcast offline status to contacts (simplified)
        await self.broadcast_status("offline")

    async def receive(self, text_data=None, bytes_data=None):
        """Handle incoming WebSocket messages from the client."""
        try:
            data = json.loads(text_data)
            msg_type = data.get("type")

            if msg_type == "PING":
                await self.send(text_data=json.dumps({"type": "PONG"}))
                
            elif msg_type == "TYPING":
                await self.handle_typing(data)
                
            elif msg_type == "READ_RECEIPT":
                await self.handle_read_receipt(data)
                
            elif msg_type in ["WEBRTC_OFFER", "WEBRTC_ANSWER", "WEBRTC_ICE_CANDIDATE", "CALL_END"]:
                await self.handle_webrtc(data)
                
        except Exception as e:
            await self.send(text_data=json.dumps({"type": "ERROR", "error": str(e)}))

    async def handle_typing(self, data):
        """Forward typing indicator to the chat members or specific user"""
        target_user = data.get("targetUserId")
        if target_user:
            await self.channel_layer.group_send(
                f"user_{target_user}",
                {
                    "type": "chat_message",
                    "message": {
                        "type": "TYPING",
                        "chatId": data.get("chatId"),
                        "userId": self.user_id,
                        "isTyping": data.get("isTyping", True)
                    }
                }
            )

    async def handle_read_receipt(self, data):
        """Forward read receipt to the sender of the message"""
        target_user = data.get("targetUserId")
        if target_user:
            await self.channel_layer.group_send(
                f"user_{target_user}",
                {
                    "type": "chat_message",
                    "message": {
                        "type": "READ_RECEIPT",
                        "chatId": data.get("chatId"),
                        "messageId": data.get("messageId"),
                        "userId": self.user_id,
                    }
                }
            )

    async def handle_webrtc(self, data):
        """Relay WebRTC signaling data between peers"""
        target_user = data.get("targetUserId")
        if target_user:
            await self.channel_layer.group_send(
                f"user_{target_user}",
                {
                    "type": "chat_message",
                    "message": {
                        "type": data.get("type"),
                        "callerId": self.user_id,
                        # Pass along the payload (SDP offer/answer or ICE candidate)
                        "payload": data.get("payload")
                    }
                }
            )

    async def broadcast_status(self, status):
        # In a real app, send to all contacts/chat groups
        pass

    async def chat_message(self, event):
        """Relay group messages to client."""
        await self.send(text_data=json.dumps(event["message"]))
