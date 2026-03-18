# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class AppUsers(models.Model):
    id = models.CharField(primary_key=True)
    username = models.TextField(unique=True)
    password = models.TextField()
    display_name = models.TextField(blank=True, null=True)
    avatar = models.TextField(blank=True, null=True)
    status = models.TextField(blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    account_type = models.TextField(blank=True, null=True)
    is_open_for_contacts = models.BooleanField(blank=True, null=True)
    is_kyc_verified = models.BooleanField(blank=True, null=True)
    kyc_verified_at = models.DateTimeField(blank=True, null=True)
    preferred_code_expiry = models.IntegerField(blank=True, null=True)
    totp_secret = models.TextField(blank=True, null=True)
    totp_enabled = models.BooleanField(blank=True, null=True)
    backup_codes = models.JSONField(blank=True, null=True)
    g8keeper_pin_hash = models.TextField(blank=True, null=True)
    g8keeper_pin_set_at = models.DateTimeField(blank=True, null=True)
    wallet_address = models.TextField(blank=True, null=True)
    company_name = models.TextField(blank=True, null=True)
    tax_id = models.TextField(blank=True, null=True)
    vat_number = models.TextField(blank=True, null=True)
    default_screen = models.TextField(blank=True, null=True)
    is_platform_team = models.BooleanField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'app_users'


class Attachments(models.Model):
    id = models.CharField(primary_key=True)
    message_id = models.CharField(blank=True, null=True)
    chat_id = models.CharField()
    sender_id = models.CharField()
    encrypted_file_path = models.TextField()
    file_iv = models.TextField()
    encrypted_filename = models.TextField()
    filename_iv = models.TextField(blank=True, null=True)
    file_size = models.IntegerField()
    mime_type = models.TextField()
    encrypted_thumbnail = models.TextField(blank=True, null=True)
    thumbnail_iv = models.TextField(blank=True, null=True)
    page_count = models.IntegerField(blank=True, null=True)
    status = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'attachments'


class AuditLogs(models.Model):
    id = models.CharField(primary_key=True)
    user_id = models.CharField()
    file_id = models.CharField(blank=True, null=True)
    folder_id = models.CharField(blank=True, null=True)
    data_room_id = models.CharField(blank=True, null=True)
    action = models.TextField()
    details = models.JSONField(blank=True, null=True)
    ip_address = models.TextField(blank=True, null=True)
    user_agent = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'audit_logs'


class BlockedUsers(models.Model):
    id = models.CharField(primary_key=True)
    blocker_id = models.CharField()
    blocked_id = models.CharField()
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'blocked_users'
        unique_together = (('blocker_id', 'blocked_id'),)


class Blocks(models.Model):
    id = models.CharField(primary_key=True)
    blocker_id = models.CharField()
    blocked_id = models.CharField()
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'blocks'
        unique_together = (('blocker_id', 'blocked_id'),)


class Calls(models.Model):
    id = models.CharField(primary_key=True)
    caller_id = models.CharField()
    receiver_id = models.CharField()
    type = models.TextField()
    status = models.TextField(blank=True, null=True)
    start_time = models.DateTimeField(blank=True, null=True)
    end_time = models.DateTimeField(blank=True, null=True)
    encrypted = models.BooleanField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'calls'


class ChannelComments(models.Model):
    id = models.CharField(primary_key=True)
    post_id = models.CharField()
    channel_id = models.CharField()
    author_id = models.CharField()
    ciphertext = models.TextField()
    iv = models.TextField()
    key_id = models.CharField(blank=True, null=True)
    parent_comment_id = models.CharField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    edited_at = models.DateTimeField(blank=True, null=True)
    deleted = models.BooleanField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'channel_comments'


class ChannelInvites(models.Model):
    id = models.CharField(primary_key=True)
    channel_id = models.CharField()
    invite_code = models.CharField(unique=True, max_length=20)
    created_by = models.CharField()
    max_uses = models.IntegerField(blank=True, null=True)
    use_count = models.IntegerField(blank=True, null=True)
    expires_at = models.DateTimeField(blank=True, null=True)
    is_active = models.BooleanField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'channel_invites'


class ChannelJoinRequests(models.Model):
    id = models.CharField(primary_key=True)
    channel_id = models.CharField()
    user_id = models.CharField()
    status = models.TextField(blank=True, null=True)
    reviewed_by = models.CharField(blank=True, null=True)
    reviewed_at = models.DateTimeField(blank=True, null=True)
    message = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'channel_join_requests'
        unique_together = (('channel_id', 'user_id'),)


class ChannelOwnershipTransfers(models.Model):
    id = models.CharField(primary_key=True)
    channel_id = models.CharField()
    from_user_id = models.CharField()
    to_user_id = models.CharField()
    status = models.TextField(blank=True, null=True)
    expires_at = models.DateTimeField()
    responded_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'channel_ownership_transfers'


class ChannelPendingInvites(models.Model):
    id = models.CharField(primary_key=True)
    channel_id = models.CharField()
    inviter_id = models.CharField()
    invitee_id = models.CharField()
    status = models.TextField(blank=True, null=True)
    responded_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'channel_pending_invites'
        unique_together = (('channel_id', 'invitee_id'),)


class ChatMembers(models.Model):
    id = models.CharField(primary_key=True)
    chat_id = models.CharField()
    user_id = models.CharField()
    role = models.TextField(blank=True, null=True)
    joined_at = models.DateTimeField(blank=True, null=True)
    is_muted = models.BooleanField(blank=True, null=True)
    is_favorite = models.BooleanField(blank=True, null=True)
    disappearing_timer = models.TextField(blank=True, null=True)
    invited_by = models.CharField(blank=True, null=True)
    member_status = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'chat_members'
        unique_together = (('chat_id', 'user_id'),)


class ChatReadStates(models.Model):
    id = models.CharField(primary_key=True)
    chat_id = models.CharField()
    user_id = models.CharField()
    last_read_message_id = models.CharField(blank=True, null=True)
    last_read_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'chat_read_states'


class Chats(models.Model):
    id = models.CharField(primary_key=True)
    type = models.TextField()
    name = models.TextField(blank=True, null=True)
    avatar = models.TextField(blank=True, null=True)
    last_message = models.TextField(blank=True, null=True)
    last_message_time = models.DateTimeField(blank=True, null=True)
    unread_count = models.IntegerField(blank=True, null=True)
    owner_id = models.CharField(blank=True, null=True)
    handle = models.CharField(unique=True, max_length=50, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    background_image = models.TextField(blank=True, null=True)
    is_verified = models.BooleanField(blank=True, null=True)
    is_public = models.BooleanField(blank=True, null=True)
    chat_disabled = models.BooleanField(blank=True, null=True)
    comments_enabled = models.BooleanField(blank=True, null=True)
    members_visible = models.BooleanField(blank=True, null=True)
    member_count = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    deleted_for_users = models.TextField(blank=True, null=True)  # This field type is a guess.

    class Meta:
        managed = False
        db_table = 'chats'


class CloudKeyBackups(models.Model):
    id = models.CharField(primary_key=True)
    user_id = models.CharField(unique=True)
    encrypted_key = models.TextField()
    iv = models.TextField()
    salt = models.TextField()
    encrypted_recovery_key = models.TextField(blank=True, null=True)
    recovery_key_iv = models.TextField(blank=True, null=True)
    recovery_key_salt = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'cloud_key_backups'


class CommentReactions(models.Model):
    id = models.CharField(primary_key=True)
    comment_id = models.CharField()
    user_id = models.CharField()
    type = models.TextField()
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'comment_reactions'
        unique_together = (('comment_id', 'user_id', 'type'),)


class Connections(models.Model):
    id = models.CharField(primary_key=True)
    user_id = models.CharField()
    connected_user_id = models.CharField()
    nickname = models.TextField(blank=True, null=True)
    is_favorite = models.BooleanField(blank=True, null=True)
    is_blocked = models.BooleanField(blank=True, null=True)
    connected_via = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'connections'
        unique_together = (('user_id', 'connected_user_id'),)


class ContactRequests(models.Model):
    id = models.CharField(primary_key=True)
    from_user_id = models.CharField()
    to_user_id = models.CharField()
    message = models.TextField(blank=True, null=True)
    status = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    responded_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'contact_requests'
        unique_together = (('from_user_id', 'to_user_id'),)


class Contacts(models.Model):
    id = models.CharField(primary_key=True)
    user_id = models.CharField()
    contact_id = models.CharField()
    nickname = models.TextField(blank=True, null=True)
    added_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'contacts'


class ConversationKeys(models.Model):
    id = models.CharField(primary_key=True)
    chat_id = models.CharField()
    user_id = models.CharField()
    encrypted_key = models.TextField()
    key_version = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'conversation_keys'


class DataRoomMembers(models.Model):
    id = models.CharField(primary_key=True)
    data_room_id = models.CharField()
    user_id = models.CharField()
    permission = models.TextField(blank=True, null=True)
    invited_by = models.CharField(blank=True, null=True)
    invited_at = models.DateTimeField(blank=True, null=True)
    last_accessed_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'data_room_members'
        unique_together = (('data_room_id', 'user_id'),)


class DataRooms(models.Model):
    id = models.CharField(primary_key=True)
    owner_id = models.CharField()
    name = models.TextField()
    description = models.TextField(blank=True, null=True)
    watermark_enabled = models.BooleanField(blank=True, null=True)
    download_restricted = models.BooleanField(blank=True, null=True)
    screenshot_blocked = models.BooleanField(blank=True, null=True)
    requires_password = models.BooleanField(blank=True, null=True)
    password_hash = models.TextField(blank=True, null=True)
    expires_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'data_rooms'


class Datag8DirectTransfers(models.Model):
    id = models.CharField(primary_key=True)
    source_file_id = models.CharField()
    sender_id = models.CharField()
    recipient_id = models.CharField()
    status = models.TextField(blank=True, null=True)
    message = models.TextField(blank=True, null=True)
    encrypted_key = models.TextField(blank=True, null=True)
    target_folder_id = models.CharField(blank=True, null=True)
    created_file_id = models.CharField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    responded_at = models.DateTimeField(blank=True, null=True)
    expires_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'datag8_direct_transfers'


class Datag8Files(models.Model):
    id = models.CharField(primary_key=True)
    owner_id = models.CharField()
    folder_id = models.CharField(blank=True, null=True)
    encrypted_file_path = models.TextField()
    file_iv = models.TextField(blank=True, null=True)
    encrypted_filename = models.TextField(blank=True, null=True)
    filename_iv = models.TextField(blank=True, null=True)
    filename = models.TextField(blank=True, null=True)
    file_size = models.IntegerField()
    mime_type = models.TextField()
    category = models.TextField(blank=True, null=True)
    encrypted_thumbnail = models.TextField(blank=True, null=True)
    thumbnail_iv = models.TextField(blank=True, null=True)
    is_encrypted = models.BooleanField(blank=True, null=True)
    source_type = models.TextField(blank=True, null=True)
    source_chat_id = models.CharField(blank=True, null=True)
    source_message_id = models.CharField(blank=True, null=True)
    is_starred = models.BooleanField(blank=True, null=True)
    starred_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    last_accessed_at = models.DateTimeField(blank=True, null=True)
    deleted_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'datag8_files'


class Datag8Folders(models.Model):
    id = models.CharField(primary_key=True)
    owner_id = models.CharField()
    parent_id = models.CharField(blank=True, null=True)
    encrypted_name = models.TextField(blank=True, null=True)
    name_iv = models.TextField(blank=True, null=True)
    name = models.TextField(blank=True, null=True)
    is_encrypted = models.BooleanField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'datag8_folders'


class Datag8Shares(models.Model):
    id = models.CharField(primary_key=True)
    file_id = models.CharField()
    folder_id = models.CharField(blank=True, null=True)
    owner_id = models.CharField()
    recipient_id = models.CharField(blank=True, null=True)
    share_token = models.CharField(unique=True, max_length=64)
    encrypted_key = models.TextField(blank=True, null=True)
    permission = models.TextField(blank=True, null=True)
    password_hash = models.TextField(blank=True, null=True)
    expires_at = models.DateTimeField(blank=True, null=True)
    access_count = models.IntegerField(blank=True, null=True)
    max_access_count = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    last_accessed_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'datag8_shares'


class DocumentCollaborators(models.Model):
    id = models.CharField(primary_key=True)
    file_id = models.CharField()
    user_id = models.CharField()
    cursor_position = models.IntegerField(blank=True, null=True)
    selection_start = models.IntegerField(blank=True, null=True)
    selection_end = models.IntegerField(blank=True, null=True)
    is_active = models.BooleanField(blank=True, null=True)
    last_active_at = models.DateTimeField(blank=True, null=True)
    session_id = models.CharField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'document_collaborators'
        unique_together = (('file_id', 'user_id'),)


class EphemeralKeyExchanges(models.Model):
    id = models.CharField(primary_key=True)
    initiator_id = models.CharField()
    initiator_public_key = models.TextField()
    exchange_token = models.CharField(unique=True, max_length=32)
    responder_id = models.CharField(blank=True, null=True)
    responder_public_key = models.TextField(blank=True, null=True)
    status = models.TextField(blank=True, null=True)
    expires_at = models.DateTimeField()
    created_at = models.DateTimeField(blank=True, null=True)
    completed_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'ephemeral_key_exchanges'


class FileAnnotations(models.Model):
    id = models.CharField(primary_key=True)
    file_id = models.CharField()
    user_id = models.CharField()
    page_number = models.IntegerField(blank=True, null=True)
    position_x = models.IntegerField(blank=True, null=True)
    position_y = models.IntegerField(blank=True, null=True)
    content = models.TextField()
    parent_id = models.CharField(blank=True, null=True)
    resolved = models.BooleanField(blank=True, null=True)
    resolved_by = models.CharField(blank=True, null=True)
    resolved_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'file_annotations'


class FileVersions(models.Model):
    id = models.CharField(primary_key=True)
    file_id = models.CharField()
    version_number = models.IntegerField()
    encrypted_file_path = models.TextField()
    file_iv = models.TextField(blank=True, null=True)
    file_size = models.IntegerField()
    created_by = models.CharField()
    comment = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'file_versions'


class Follows(models.Model):
    id = models.CharField(primary_key=True)
    follower_id = models.CharField()
    following_id = models.CharField()
    status = models.TextField()
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'follows'
        unique_together = (('follower_id', 'following_id'),)


class G8ShieldBackups(models.Model):
    id = models.CharField(primary_key=True)
    user_id = models.CharField(unique=True)
    encrypted_bundle = models.TextField()
    iv = models.TextField()
    salt = models.TextField()
    key_count = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'g8shield_backups'


class InterconnectCodes(models.Model):
    id = models.CharField(primary_key=True)
    user_id = models.CharField()
    code = models.CharField(unique=True, max_length=8)
    expires_at = models.DateTimeField()
    used_by = models.CharField(blank=True, null=True)
    used_at = models.DateTimeField(blank=True, null=True)
    is_active = models.BooleanField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'interconnect_codes'


class MeetingInvites(models.Model):
    id = models.CharField(primary_key=True)
    meeting_id = models.CharField()
    invited_email = models.TextField(blank=True, null=True)
    invited_user_id = models.CharField(blank=True, null=True)
    invited_by = models.CharField()
    status = models.TextField()
    decline_reason = models.TextField(blank=True, null=True)
    responded_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'meeting_invites'


class MeetingParticipants(models.Model):
    id = models.CharField(primary_key=True)
    meeting_id = models.CharField()
    user_id = models.CharField()
    role = models.TextField()
    status = models.TextField()
    joined_at = models.DateTimeField(blank=True, null=True)
    left_at = models.DateTimeField(blank=True, null=True)
    is_muted = models.BooleanField(blank=True, null=True)
    is_video_off = models.BooleanField(blank=True, null=True)
    is_hand_raised = models.BooleanField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'meeting_participants'


class Meetings(models.Model):
    id = models.CharField(primary_key=True)
    host_id = models.CharField()
    title = models.TextField()
    description = models.TextField(blank=True, null=True)
    meeting_code = models.CharField(unique=True, max_length=12)
    password = models.CharField(max_length=20, blank=True, null=True)
    type = models.TextField()
    status = models.TextField()
    scheduled_start = models.DateTimeField(blank=True, null=True)
    scheduled_end = models.DateTimeField(blank=True, null=True)
    actual_start = models.DateTimeField(blank=True, null=True)
    actual_end = models.DateTimeField(blank=True, null=True)
    max_participants = models.IntegerField(blank=True, null=True)
    waiting_room_enabled = models.BooleanField(blank=True, null=True)
    recording_enabled = models.BooleanField(blank=True, null=True)
    screen_share_enabled = models.BooleanField(blank=True, null=True)
    chat_enabled = models.BooleanField(blank=True, null=True)
    settings = models.JSONField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'meetings'


class MessageDeletions(models.Model):
    id = models.CharField(primary_key=True)
    message_id = models.CharField()
    user_id = models.CharField()
    deleted_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'message_deletions'


class MessageReactions(models.Model):
    id = models.CharField(primary_key=True)
    message_id = models.CharField()
    user_id = models.CharField()
    reaction = models.TextField()
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'message_reactions'


class Messages(models.Model):
    id = models.CharField(primary_key=True)
    chat_id = models.CharField()
    sender_id = models.CharField()
    ciphertext = models.TextField()
    iv = models.TextField()
    key_id = models.CharField(blank=True, null=True)
    message_type = models.TextField(blank=True, null=True)
    metadata = models.JSONField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    edited_at = models.DateTimeField(blank=True, null=True)
    deleted = models.BooleanField(blank=True, null=True)
    forwarded_from_message_id = models.CharField(blank=True, null=True)
    forwarded_from_chat_id = models.CharField(blank=True, null=True)
    forwarded_from_sender_id = models.CharField(blank=True, null=True)
    forwarded_from_sender_name = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'messages'


class Notifications(models.Model):
    id = models.CharField(primary_key=True)
    user_id = models.CharField()
    actor_id = models.CharField()
    type = models.CharField()
    post_id = models.CharField(blank=True, null=True)
    comment_id = models.CharField(blank=True, null=True)
    content = models.TextField(blank=True, null=True)
    read = models.BooleanField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    module = models.CharField()
    chat_id = models.CharField(blank=True, null=True)
    meeting_id = models.CharField(blank=True, null=True)
    file_id = models.CharField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'notifications'


class PollOptions(models.Model):
    id = models.CharField(primary_key=True)
    poll_id = models.CharField()
    encrypted_text = models.TextField()
    text_iv = models.TextField()
    encrypted_image = models.TextField(blank=True, null=True)
    image_iv = models.TextField(blank=True, null=True)
    order_index = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'poll_options'


class PollVotes(models.Model):
    id = models.CharField(primary_key=True)
    poll_id = models.CharField()
    option_id = models.CharField()
    user_id = models.CharField()
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'poll_votes'
        unique_together = (('poll_id', 'option_id', 'user_id'),)


class Polls(models.Model):
    id = models.CharField(primary_key=True)
    chat_id = models.CharField()
    message_id = models.CharField(blank=True, null=True)
    creator_id = models.CharField()
    encrypted_question = models.TextField()
    question_iv = models.TextField()
    encrypted_image = models.TextField(blank=True, null=True)
    image_iv = models.TextField(blank=True, null=True)
    allow_multiple_votes = models.BooleanField(blank=True, null=True)
    is_anonymous = models.BooleanField(blank=True, null=True)
    expires_at = models.DateTimeField(blank=True, null=True)
    is_closed = models.BooleanField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'polls'


class PostBookmarks(models.Model):
    id = models.CharField(primary_key=True)
    post_id = models.CharField()
    user_id = models.CharField()
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'post_bookmarks'
        unique_together = (('post_id', 'user_id'),)


class PostBoosts(models.Model):
    id = models.CharField(primary_key=True)
    post_id = models.CharField()
    booster_id = models.CharField()
    recipient_id = models.CharField()
    tier = models.TextField()
    amount = models.DecimalField(max_digits=18, decimal_places=8)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'post_boosts'


class PostComments(models.Model):
    id = models.CharField(primary_key=True)
    post_id = models.CharField()
    author_id = models.CharField()
    content = models.TextField()
    parent_comment_id = models.CharField(blank=True, null=True)
    media_url = models.TextField(blank=True, null=True)
    media_type = models.TextField(blank=True, null=True)
    link_url = models.TextField(blank=True, null=True)
    link_title = models.TextField(blank=True, null=True)
    link_description = models.TextField(blank=True, null=True)
    link_image = models.TextField(blank=True, null=True)
    reaction_count = models.IntegerField(blank=True, null=True)
    deleted = models.BooleanField(blank=True, null=True)
    is_edited = models.BooleanField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    edited_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'post_comments'


class PostMedia(models.Model):
    id = models.CharField(primary_key=True)
    post_id = models.CharField()
    type = models.TextField()
    url = models.TextField()
    thumbnail_url = models.TextField(blank=True, null=True)
    width = models.IntegerField(blank=True, null=True)
    height = models.IntegerField(blank=True, null=True)
    sort_order = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    processing_status = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'post_media'


class PostReactions(models.Model):
    id = models.CharField(primary_key=True)
    post_id = models.CharField()
    user_id = models.CharField()
    type = models.TextField()
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'post_reactions'
        unique_together = (('post_id', 'user_id', 'type'),)


class PostViews(models.Model):
    id = models.CharField(primary_key=True)
    post_id = models.CharField()
    viewer_id = models.CharField()
    viewed_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'post_views'
        unique_together = (('post_id', 'viewer_id'),)


class Posts(models.Model):
    id = models.CharField(primary_key=True)
    author_id = models.CharField()
    content = models.TextField(blank=True, null=True)
    html_content = models.TextField(blank=True, null=True)
    post_type = models.TextField()
    visibility = models.TextField()
    comment_permission = models.TextField()
    hashtags = models.TextField(blank=True, null=True)  # This field type is a guess.
    mentions = models.TextField(blank=True, null=True)  # This field type is a guess.
    link_url = models.TextField(blank=True, null=True)
    link_title = models.TextField(blank=True, null=True)
    link_description = models.TextField(blank=True, null=True)
    link_image = models.TextField(blank=True, null=True)
    article_title = models.TextField(blank=True, null=True)
    article_subtitle = models.TextField(blank=True, null=True)
    article_hero_url = models.TextField(blank=True, null=True)
    is_repost = models.BooleanField(blank=True, null=True)
    original_post_id = models.CharField(blank=True, null=True)
    quote_content = models.TextField(blank=True, null=True)
    metadata = models.TextField(blank=True, null=True)
    is_pinned = models.BooleanField(blank=True, null=True)
    is_edited = models.BooleanField(blank=True, null=True)
    deleted = models.BooleanField(blank=True, null=True)
    view_count = models.IntegerField(blank=True, null=True)
    reaction_count = models.IntegerField(blank=True, null=True)
    comment_count = models.IntegerField(blank=True, null=True)
    repost_count = models.IntegerField(blank=True, null=True)
    boost_total = models.DecimalField(max_digits=18, decimal_places=8, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    edited_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'posts'


class SecretChatMembers(models.Model):
    id = models.CharField(primary_key=True)
    secret_chat_id = models.CharField()
    user_id = models.CharField()
    joined_at = models.DateTimeField(blank=True, null=True)
    is_muted = models.BooleanField(blank=True, null=True)
    deleted_locally = models.BooleanField(blank=True, null=True)
    deleted_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'secret_chat_members'
        unique_together = (('secret_chat_id', 'user_id'),)


class SecretChats(models.Model):
    id = models.CharField(primary_key=True)
    created_at = models.DateTimeField(blank=True, null=True)
    exchange_token = models.CharField(blank=True, null=True)
    self_destruct_timer = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'secret_chats'


class SecretConversationKeys(models.Model):
    id = models.CharField(primary_key=True)
    secret_chat_id = models.CharField()
    user_id = models.CharField()
    key_verification_hash = models.TextField(blank=True, null=True)
    key_version = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'secret_conversation_keys'
        unique_together = (('secret_chat_id', 'user_id'),)


class SecretMessages(models.Model):
    id = models.CharField(primary_key=True)
    secret_chat_id = models.CharField()
    sender_id = models.CharField()
    ciphertext = models.TextField()
    iv = models.TextField()
    message_type = models.TextField(blank=True, null=True)
    metadata = models.JSONField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    read_at = models.DateTimeField(blank=True, null=True)
    self_destruct_seconds = models.IntegerField(blank=True, null=True)
    deleted = models.BooleanField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'secret_messages'


class Sessions(models.Model):
    sid = models.CharField(primary_key=True)
    sess = models.JSONField()
    expire = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'sessions'


class SqProfiles(models.Model):
    id = models.CharField(primary_key=True)
    user_id = models.CharField(unique=True)
    square_bio = models.TextField(blank=True, null=True)
    banner_image = models.TextField(blank=True, null=True)
    website = models.TextField(blank=True, null=True)
    location = models.TextField(blank=True, null=True)
    square_visibility = models.TextField()
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'sq_profiles'


class SqUserInterests(models.Model):
    id = models.CharField(primary_key=True)
    user_id = models.CharField()
    category = models.TextField()
    subcategory = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'sq_user_interests'
        unique_together = (('user_id', 'category', 'subcategory'),)


class StarredMessages(models.Model):
    id = models.CharField(primary_key=True)
    message_id = models.CharField()
    chat_id = models.CharField()
    user_id = models.CharField()
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'starred_messages'
        unique_together = (('message_id', 'user_id'),)


class StoragePackages(models.Model):
    id = models.CharField(primary_key=True)
    user_id = models.CharField()
    size_bytes = models.IntegerField()
    payment_id = models.CharField(blank=True, null=True)
    status = models.TextField(blank=True, null=True)
    purchased_at = models.DateTimeField(blank=True, null=True)
    expires_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'storage_packages'


class StorageUsage(models.Model):
    id = models.CharField(primary_key=True)
    user_id = models.CharField(unique=True)
    total_used = models.IntegerField(blank=True, null=True)
    documents_used = models.IntegerField(blank=True, null=True)
    videos_used = models.IntegerField(blank=True, null=True)
    music_used = models.IntegerField(blank=True, null=True)
    images_used = models.IntegerField(blank=True, null=True)
    chat_media_used = models.IntegerField(blank=True, null=True)
    other_used = models.IntegerField(blank=True, null=True)
    last_updated = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'storage_usage'


class SuggestionIgnores(models.Model):
    id = models.CharField(primary_key=True)
    user_id = models.CharField()
    ignored_user_id = models.CharField()
    ignore_count = models.IntegerField()
    last_ignored_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'suggestion_ignores'
        unique_together = (('user_id', 'ignored_user_id'),)


class TeamVaultEntries(models.Model):
    id = models.CharField(primary_key=True)
    team_id = models.CharField()
    created_by = models.CharField()
    last_modified_by = models.CharField(blank=True, null=True)
    category = models.TextField()
    encrypted_title = models.TextField(blank=True, null=True)
    encrypted_username = models.TextField(blank=True, null=True)
    encrypted_password = models.TextField(blank=True, null=True)
    encrypted_url = models.TextField(blank=True, null=True)
    encrypted_notes = models.TextField(blank=True, null=True)
    encrypted_data = models.TextField(blank=True, null=True)
    iv = models.TextField()
    favicon_url = models.TextField(blank=True, null=True)
    is_favorite = models.BooleanField(blank=True, null=True)
    folder_id = models.CharField(blank=True, null=True)
    last_password_change = models.DateTimeField(blank=True, null=True)
    password_strength = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'team_vault_entries'


class TeamVaultEntryHistory(models.Model):
    id = models.CharField(primary_key=True)
    entry_id = models.CharField()
    team_id = models.CharField()
    modified_by = models.CharField()
    action = models.TextField()
    encrypted_snapshot = models.TextField(blank=True, null=True)
    snapshot_iv = models.TextField(blank=True, null=True)
    change_description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'team_vault_entry_history'


class TeamVaultInvitations(models.Model):
    id = models.CharField(primary_key=True)
    team_id = models.CharField()
    invited_username = models.TextField()
    invited_by = models.CharField()
    role = models.TextField()
    status = models.TextField()
    expires_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    responded_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'team_vault_invitations'


class TeamVaultMembers(models.Model):
    id = models.CharField(primary_key=True)
    team_id = models.CharField()
    user_id = models.CharField()
    role = models.TextField()
    encrypted_team_key = models.TextField(blank=True, null=True)
    invited_by = models.CharField(blank=True, null=True)
    invited_at = models.DateTimeField(blank=True, null=True)
    accepted_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'team_vault_members'


class TeamVaults(models.Model):
    id = models.CharField(primary_key=True)
    name = models.TextField()
    description = models.TextField(blank=True, null=True)
    icon = models.TextField(blank=True, null=True)
    owner_id = models.CharField()
    encrypted_team_key = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'team_vaults'


class UserDevices(models.Model):
    id = models.CharField(primary_key=True)
    user_id = models.CharField()
    device_name = models.TextField(blank=True, null=True)
    identity_public_key = models.TextField()
    signed_pre_key = models.TextField()
    pre_key_signature = models.TextField()
    one_time_pre_keys = models.JSONField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    last_active_at = models.DateTimeField(blank=True, null=True)
    is_active = models.BooleanField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'user_devices'


class UserReports(models.Model):
    id = models.CharField(primary_key=True)
    reporter_id = models.CharField()
    reported_id = models.CharField()
    reason = models.TextField()
    details = models.TextField(blank=True, null=True)
    chat_id = models.CharField(blank=True, null=True)
    message_id = models.CharField(blank=True, null=True)
    status = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    resolved_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'user_reports'


class Users(models.Model):
    id = models.CharField(primary_key=True)
    email = models.CharField(unique=True)
    password_hash = models.TextField()
    username = models.CharField(unique=True, blank=True, null=True)
    first_name = models.CharField(blank=True, null=True)
    last_name = models.CharField(blank=True, null=True)
    profile_image_url = models.CharField(blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    onboarding_complete = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    totp_secret = models.TextField(blank=True, null=True)
    totp_enabled = models.BooleanField(blank=True, null=True)
    backup_codes = models.JSONField(blank=True, null=True)
    vault_recovery_password_hash = models.TextField(blank=True, null=True)
    vault_backup_enabled = models.BooleanField(blank=True, null=True)
    email_verified = models.BooleanField(blank=True, null=True)
    email_verified_at = models.DateTimeField(blank=True, null=True)
    email_verification_code = models.TextField(blank=True, null=True)
    email_verification_expires = models.DateTimeField(blank=True, null=True)
    email_verification_attempts = models.IntegerField(blank=True, null=True)
    email_verification_request_count = models.IntegerField(blank=True, null=True)
    email_verification_window_start = models.DateTimeField(blank=True, null=True)
    password_reset_token = models.TextField(blank=True, null=True)
    password_reset_expires = models.DateTimeField(blank=True, null=True)
    password_reset_request_count = models.IntegerField(blank=True, null=True)
    password_reset_window_start = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'users'


class VaultEntries(models.Model):
    id = models.CharField(primary_key=True)
    user_id = models.CharField()
    category = models.TextField()
    encrypted_title = models.TextField(blank=True, null=True)
    encrypted_username = models.TextField(blank=True, null=True)
    encrypted_password = models.TextField(blank=True, null=True)
    encrypted_url = models.TextField(blank=True, null=True)
    encrypted_notes = models.TextField(blank=True, null=True)
    encrypted_data = models.TextField(blank=True, null=True)
    iv = models.TextField()
    favicon_url = models.TextField(blank=True, null=True)
    is_favorite = models.BooleanField(blank=True, null=True)
    folder_id = models.CharField(blank=True, null=True)
    last_password_change = models.DateTimeField(blank=True, null=True)
    password_strength = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'vault_entries'


class VaultFolders(models.Model):
    id = models.CharField(primary_key=True)
    user_id = models.CharField()
    name = models.TextField()
    icon = models.TextField(blank=True, null=True)
    color = models.TextField(blank=True, null=True)
    parent_id = models.CharField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'vault_folders'


class VaultKeyBackups(models.Model):
    id = models.CharField(primary_key=True)
    user_id = models.CharField()
    chat_id = models.CharField()
    encrypted_chat_key = models.TextField()
    key_iv = models.TextField()
    key_id = models.CharField(blank=True, null=True)
    key_version = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'vault_key_backups'
        unique_together = (('user_id', 'chat_id'),)


class VaultSharedEntries(models.Model):
    id = models.CharField(primary_key=True)
    entry_id = models.CharField()
    owner_id = models.CharField()
    shared_with_id = models.CharField()
    encrypted_key = models.TextField()
    can_edit = models.BooleanField(blank=True, null=True)
    expires_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'vault_shared_entries'
        unique_together = (('entry_id', 'shared_with_id'),)


class WalletAccounts(models.Model):
    id = models.CharField(primary_key=True)
    wallet_id = models.CharField()
    chain_id = models.TextField()
    address = models.TextField()
    derivation_path = models.TextField(blank=True, null=True)
    is_primary = models.BooleanField(blank=True, null=True)
    label = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'wallet_accounts'
        unique_together = (('chain_id', 'address'),)


class WalletAddressBook(models.Model):
    id = models.CharField(primary_key=True)
    wallet_id = models.CharField()
    name = models.TextField()
    address = models.TextField()
    chain_id = models.TextField()
    company_name = models.TextField(blank=True, null=True)
    contact_person = models.TextField(blank=True, null=True)
    street = models.TextField(blank=True, null=True)
    postal_code = models.TextField(blank=True, null=True)
    city = models.TextField(blank=True, null=True)
    country = models.TextField(blank=True, null=True)
    tax_id = models.TextField(blank=True, null=True)
    vat_number = models.TextField(blank=True, null=True)
    email = models.TextField(blank=True, null=True)
    phone = models.TextField(blank=True, null=True)
    website = models.TextField(blank=True, null=True)
    linked_user_id = models.CharField(blank=True, null=True)
    linked_username = models.TextField(blank=True, null=True)
    notes = models.TextField(blank=True, null=True)
    is_favorite = models.BooleanField(blank=True, null=True)
    is_verified = models.BooleanField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'wallet_address_book'
        unique_together = (('wallet_id', 'chain_id', 'address'),)


class WalletAuditLogs(models.Model):
    id = models.CharField(primary_key=True)
    wallet_id = models.CharField()
    user_id = models.CharField()
    action = models.TextField()
    details = models.JSONField(blank=True, null=True)
    ip_address = models.TextField(blank=True, null=True)
    user_agent = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'wallet_audit_logs'


class WalletTransactions(models.Model):
    id = models.CharField(primary_key=True)
    wallet_id = models.CharField()
    account_id = models.CharField(blank=True, null=True)
    tx_hash = models.TextField()
    chain_id = models.TextField()
    type = models.TextField()
    status = models.TextField(blank=True, null=True)
    amount = models.TextField()
    token_symbol = models.TextField()
    token_address = models.TextField(blank=True, null=True)
    token_decimals = models.IntegerField(blank=True, null=True)
    from_address = models.TextField()
    to_address = models.TextField()
    label = models.TextField(blank=True, null=True)
    category = models.TextField(blank=True, null=True)
    notes = models.TextField(blank=True, null=True)
    contact_user_id = models.CharField(blank=True, null=True)
    contact_username = models.TextField(blank=True, null=True)
    invoice_number = models.TextField(blank=True, null=True)
    purpose = models.TextField(blank=True, null=True)
    external_reference = models.TextField(blank=True, null=True)
    sender_company_name = models.TextField(blank=True, null=True)
    sender_street = models.TextField(blank=True, null=True)
    sender_postal_code = models.TextField(blank=True, null=True)
    sender_city = models.TextField(blank=True, null=True)
    sender_country = models.TextField(blank=True, null=True)
    sender_tax_id = models.TextField(blank=True, null=True)
    recipient_company_name = models.TextField(blank=True, null=True)
    recipient_street = models.TextField(blank=True, null=True)
    recipient_postal_code = models.TextField(blank=True, null=True)
    recipient_city = models.TextField(blank=True, null=True)
    recipient_country = models.TextField(blank=True, null=True)
    recipient_tax_id = models.TextField(blank=True, null=True)
    datag8_file_ids = models.TextField(blank=True, null=True)  # This field type is a guess.
    gas_used = models.TextField(blank=True, null=True)
    gas_fee = models.TextField(blank=True, null=True)
    gas_price = models.TextField(blank=True, null=True)
    block_number = models.IntegerField(blank=True, null=True)
    block_timestamp = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    labeled_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'wallet_transactions'


class Wallets(models.Model):
    id = models.CharField(primary_key=True)
    user_id = models.CharField(unique=True)
    name = models.TextField(blank=True, null=True)
    pin_hash = models.TextField()
    encrypted_seed = models.TextField(blank=True, null=True)
    seed_iv = models.TextField(blank=True, null=True)
    is_imported = models.BooleanField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    last_accessed_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'wallets'
