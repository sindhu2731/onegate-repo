from rest_framework import serializers
from .models import (
    Chat, ChatMember, Message, UserDevice, ConversationKey, VaultKeyBackup,
    Attachment, MessageReaction, Contact, BlockedUser, Poll, PollOption,
    PollVote, Call, Meeting, MeetingParticipant, ChannelInvite, UserProfile
)
from django.contrib.auth import get_user_model
User = get_user_model()

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class UserSerializer(serializers.ModelSerializer):
    profile = UserProfileSerializer(read_only=True)
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'profile']

class ChatMemberSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = ChatMember
        fields = '__all__'

class ChatSerializer(serializers.ModelSerializer):
    members = ChatMemberSerializer(many=True, read_only=True)
    class Meta:
        model = Chat
        fields = '__all__'

class AttachmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attachment
        fields = '__all__'

class MessageReactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = MessageReaction
        fields = '__all__'

class MessageSerializer(serializers.ModelSerializer):
    attachments = AttachmentSerializer(many=True, read_only=True)
    reactions = MessageReactionSerializer(many=True, read_only=True)
    
    class Meta:
        model = Message
        fields = '__all__'

class UserDeviceSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserDevice
        fields = '__all__'

class ConversationKeySerializer(serializers.ModelSerializer):
    class Meta:
        model = ConversationKey
        fields = '__all__'

class VaultKeyBackupSerializer(serializers.ModelSerializer):
    class Meta:
        model = VaultKeyBackup
        fields = '__all__'

class ContactSerializer(serializers.ModelSerializer):
    contact = UserSerializer(read_only=True)
    class Meta:
        model = Contact
        fields = '__all__'

class PollOptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = PollOption
        fields = '__all__'

class PollSerializer(serializers.ModelSerializer):
    options = PollOptionSerializer(many=True, read_only=True)
    class Meta:
        model = Poll
        fields = '__all__'

class CallSerializer(serializers.ModelSerializer):
    class Meta:
        model = Call
        fields = '__all__'

class MeetingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Meeting
        fields = '__all__'

class ChannelInviteSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChannelInvite
        fields = '__all__'
