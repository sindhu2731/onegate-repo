from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import (
    Chat, ChatMember, Message, UserDevice, ConversationKey, VaultKeyBackup,
    Attachment, MessageReaction, Contact, BlockedUser, Poll, Call, Meeting, ChannelInvite
)
from .serializers import (
    ChatSerializer, MessageSerializer, UserDeviceSerializer, ConversationKeySerializer,
    VaultKeyBackupSerializer, AttachmentSerializer, ContactSerializer, PollSerializer,
    CallSerializer, MeetingSerializer, ChannelInviteSerializer, UserSerializer
)

class UserDeviceViewSet(viewsets.ModelViewSet):
    """Endpoints for E2E identity keys and pre-keys"""
    serializer_class = UserDeviceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return UserDevice.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
        
    @action(detail=False, methods=['get'])
    def bundle(self, request):
        """Get the key bundle for a target user to start E2E chat"""
        target_user_id = request.query_params.get('userId')
        device = UserDevice.objects.filter(user_id=target_user_id, is_active=True).first()
        if not device:
            return Response({"error": "No active device found for user."}, status=status.HTTP_404_NOT_FOUND)
        return Response(UserDeviceSerializer(device).data)

class ChatViewSet(viewsets.ModelViewSet):
    """Endpoints for Direct, Group, and Channel chats"""
    serializer_class = ChatSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Users can only see chats they are a member of
        return Chat.objects.filter(members__user=self.request.user)
        
    def perform_create(self, serializer):
        chat = serializer.save()
        # Ensure the creator is added as a member
        ChatMember.objects.create(chat=chat, user=self.request.user, role='owner' if chat.type == 'channel' else 'member')

class MessageViewSet(viewsets.ModelViewSet):
    """Endpoints for sending and fetching messages"""
    serializer_class = MessageSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        chat_id = self.request.query_params.get('chatId')
        if chat_id:
            return Message.objects.filter(chat_id=chat_id).order_by('created_at')
        # Otherwise, return messages from chats the user is in
        return Message.objects.filter(chat__members__user=self.request.user).order_by('created_at')

    def perform_create(self, serializer):
        serializer.save(sender=self.request.user)

class ConversationKeyViewSet(viewsets.ModelViewSet):
    """Endpoints for fetching encrypted chat keys per user"""
    serializer_class = ConversationKeySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return ConversationKey.objects.filter(user=self.request.user)

class VaultKeyBackupViewSet(viewsets.ModelViewSet):
    """Endpoints for Vault Recovery keys"""
    serializer_class = VaultKeyBackupSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return VaultKeyBackup.objects.filter(user=self.request.user)

class ContactViewSet(viewsets.ModelViewSet):
    serializer_class = ContactSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Contact.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class MeetingViewSet(viewsets.ModelViewSet):
    """Endpoints for Video Meetings"""
    serializer_class = MeetingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Meeting.objects.filter(participants__user=self.request.user)

class CallViewSet(viewsets.ModelViewSet):
    """Endpoints for Voice/Video Calls logs and starts"""
    serializer_class = CallSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Call.objects.filter(caller=self.request.user) | Call.objects.filter(receiver=self.request.user)
