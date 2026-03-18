import uuid
from django.db import models
from django.conf import settings

class UserProfile(models.Model):
    """
    Extends the default Django User model with fields from the Node.js appUsers table.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='profile')
    display_name = models.CharField(max_length=255, blank=True, null=True)
    avatar = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=50, default='offline')
    bio = models.TextField(blank=True, null=True)
    
    ACCOUNT_TYPES = (
        ('public', 'Public'),
        ('private', 'Private'),
        ('vip', 'VIP'),
    )
    account_type = models.CharField(max_length=20, choices=ACCOUNT_TYPES, default='private')
    
    # VIP & Interconnect
    is_open_for_contacts = models.BooleanField(default=True)
    is_kyc_verified = models.BooleanField(default=False)
    kyc_verified_at = models.DateTimeField(blank=True, null=True)
    preferred_code_expiry = models.IntegerField(default=30)
    
    # G8Keeper (Secret Chat)
    g8keeper_pin_hash = models.TextField(blank=True, null=True)
    g8keeper_pin_set_at = models.DateTimeField(blank=True, null=True)
    
    # Wallet
    wallet_address = models.CharField(max_length=255, blank=True, null=True)
    company_name = models.CharField(max_length=255, blank=True, null=True)
    tax_id = models.CharField(max_length=255, blank=True, null=True)
    vat_number = models.CharField(max_length=255, blank=True, null=True)
    is_platform_team = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.user.username}'s Profile"

class UserDevice(models.Model):
    """E2E Device Keys for X3DH key exchange"""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='devices')
    device_name = models.CharField(max_length=255, default='Browser')
    identity_public_key = models.TextField()  # Base64
    signed_pre_key = models.TextField() # Base64
    pre_key_signature = models.TextField() # Base64
    one_time_pre_keys = models.JSONField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    last_active_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

class Chat(models.Model):
    """Direct, Group, or Channel chat"""
    TYPES = (
        ('direct', 'Direct'),
        ('group', 'Group'),
        ('channel', 'Channel'),
    )
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    type = models.CharField(max_length=50, choices=TYPES, default='direct')
    name = models.CharField(max_length=255, blank=True, null=True)
    avatar = models.TextField(blank=True, null=True)
    last_message = models.TextField(blank=True, null=True)
    last_message_time = models.DateTimeField(blank=True, null=True)
    unread_count = models.IntegerField(default=0)
    
    # Channel specific
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='owned_channels')
    handle = models.CharField(max_length=50, unique=True, null=True, blank=True)
    description = models.TextField(blank=True, null=True)
    background_image = models.TextField(blank=True, null=True)
    is_verified = models.BooleanField(default=False)
    is_public = models.BooleanField(default=True)
    chat_disabled = models.BooleanField(default=False)
    comments_enabled = models.BooleanField(default=True)
    members_visible = models.BooleanField(default=True)
    member_count = models.IntegerField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)

class ChatMember(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    chat = models.ForeignKey(Chat, on_delete=models.CASCADE, related_name='members')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='chat_memberships')
    
    ROLES = (('member', 'Member'), ('moderator', 'Moderator'), ('owner', 'Owner'))
    role = models.CharField(max_length=50, choices=ROLES, default='member')
    
    joined_at = models.DateTimeField(auto_now_add=True)
    is_muted = models.BooleanField(default=False)
    is_favorite = models.BooleanField(default=False)
    
    TIMERS = (('off', 'Off'), ('24h', '24 Hours'), ('7d', '7 Days'), ('90d', '90 Days'))
    disappearing_timer = models.CharField(max_length=50, choices=TIMERS, default='off')
    
    # Channel specific
    invited_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='channel_invites_sent')
    STATUSES = (('active', 'Active'), ('banned', 'Banned'))
    member_status = models.CharField(max_length=50, choices=STATUSES, default='active')
    
    class Meta:
        unique_together = ('chat', 'user')

class Message(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    chat = models.ForeignKey(Chat, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='sent_messages')
    
    # E2E Encryption Fields
    ciphertext = models.TextField()  # Base64
    iv = models.TextField() # Base64
    key_id = models.CharField(max_length=255, blank=True, null=True)
    
    message_type = models.CharField(max_length=50, default='text')
    metadata = models.JSONField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    edited_at = models.DateTimeField(blank=True, null=True)
    deleted = models.BooleanField(default=False)
    
    # Forwarded refs
    forwarded_from_message_id = models.CharField(max_length=255, blank=True, null=True)
    forwarded_from_chat_id = models.CharField(max_length=255, blank=True, null=True)
    forwarded_from_sender_id = models.CharField(max_length=255, blank=True, null=True)
    forwarded_from_sender_name = models.CharField(max_length=255, blank=True, null=True)

class ConversationKey(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    chat = models.ForeignKey(Chat, on_delete=models.CASCADE, related_name='conversation_keys')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='chat_keys')
    encrypted_key = models.TextField()  # Base64
    key_version = models.IntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

class VaultKeyBackup(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    chat = models.ForeignKey(Chat, on_delete=models.CASCADE)
    encrypted_chat_key = models.TextField()
    key_iv = models.TextField()
    key_id = models.CharField(max_length=255, blank=True, null=True)
    key_version = models.IntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class Attachment(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    message = models.ForeignKey(Message, on_delete=models.SET_NULL, null=True, blank=True, related_name='attachments')
    chat = models.ForeignKey(Chat, on_delete=models.CASCADE)
    sender = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    
    encrypted_file_path = models.TextField()
    file_iv = models.TextField()
    encrypted_filename = models.TextField()
    filename_iv = models.TextField(blank=True, null=True)
    file_size = models.BigIntegerField()
    mime_type = models.CharField(max_length=255)
    
    encrypted_thumbnail = models.TextField(blank=True, null=True)
    thumbnail_iv = models.TextField(blank=True, null=True)
    page_count = models.IntegerField(blank=True, null=True)
    
    status = models.CharField(max_length=50, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

class MessageReaction(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    message = models.ForeignKey(Message, on_delete=models.CASCADE, related_name='reactions')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    reaction = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

class Contact(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='contacts')
    contact = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='contacted_by')
    nickname = models.CharField(max_length=255, blank=True, null=True)
    added_at = models.DateTimeField(auto_now_add=True)

class BlockedUser(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    blocker = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='blocking')
    blocked = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='blocked_by')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('blocker', 'blocked')

class Poll(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    chat = models.ForeignKey(Chat, on_delete=models.CASCADE)
    message = models.ForeignKey(Message, on_delete=models.SET_NULL, null=True, blank=True)
    creator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    encrypted_question = models.TextField()
    question_iv = models.TextField()
    allow_multiple_votes = models.BooleanField(default=False)
    is_anonymous = models.BooleanField(default=False)
    expires_at = models.DateTimeField(blank=True, null=True)
    is_closed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

class PollOption(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    poll = models.ForeignKey(Poll, on_delete=models.CASCADE, related_name='options')
    encrypted_text = models.TextField()
    text_iv = models.TextField()
    order_index = models.IntegerField(default=0)

class PollVote(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    poll = models.ForeignKey(Poll, on_delete=models.CASCADE, related_name='votes')
    option = models.ForeignKey(PollOption, on_delete=models.CASCADE, related_name='votes')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('poll', 'option', 'user')

class Call(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    caller = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='calls_made')
    receiver = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='calls_received')
    type = models.CharField(max_length=50, default='voice')
    status = models.CharField(max_length=50, default='pending')
    start_time = models.DateTimeField(blank=True, null=True)
    end_time = models.DateTimeField(blank=True, null=True)
    encrypted = models.BooleanField(default=True)

class Meeting(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    host = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='hosted_meetings')
    title = models.TextField()
    description = models.TextField(blank=True, null=True)
    meeting_code = models.CharField(max_length=20, unique=True)
    password = models.CharField(max_length=50, blank=True, null=True)
    type = models.CharField(max_length=50, default='instant')
    status = models.CharField(max_length=50, default='scheduled')
    scheduled_start = models.DateTimeField(blank=True, null=True)
    scheduled_end = models.DateTimeField(blank=True, null=True)
    actual_start = models.DateTimeField(blank=True, null=True)
    actual_end = models.DateTimeField(blank=True, null=True)
    max_participants = models.IntegerField(default=100)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class MeetingParticipant(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    meeting = models.ForeignKey(Meeting, on_delete=models.CASCADE, related_name='participants')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    role = models.CharField(max_length=50, default='participant')
    status = models.CharField(max_length=50, default='invited')
    joined_at = models.DateTimeField(blank=True, null=True)
    left_at = models.DateTimeField(blank=True, null=True)
    is_muted = models.BooleanField(default=False)
    is_video_off = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)

class ChannelInvite(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    channel = models.ForeignKey(Chat, on_delete=models.CASCADE, related_name='invites')
    invite_code = models.CharField(max_length=50, unique=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    max_uses = models.IntegerField(blank=True, null=True)
    use_count = models.IntegerField(default=0)
    expires_at = models.DateTimeField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
