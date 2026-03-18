from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ChatViewSet, MessageViewSet, UserDeviceViewSet, ContactViewSet,
    ConversationKeyViewSet, VaultKeyBackupViewSet, MeetingViewSet, CallViewSet
)

router = DefaultRouter()
router.register(r'chats', ChatViewSet, basename='chat')
router.register(r'messages', MessageViewSet, basename='message')
router.register(r'devices', UserDeviceViewSet, basename='device')
router.register(r'contacts', ContactViewSet, basename='contact')
router.register(r'conversation-keys', ConversationKeyViewSet, basename='conversation-key')
router.register(r'vault-key-backups', VaultKeyBackupViewSet, basename='vault-key-backup')
router.register(r'meetings', MeetingViewSet, basename='meeting')
router.register(r'calls', CallViewSet, basename='call')

urlpatterns = [
    path('api/', include(router.urls)),
]
