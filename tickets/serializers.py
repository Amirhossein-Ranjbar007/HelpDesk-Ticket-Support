from rest_framework import serializers
from .models import Ticket, Category, Attachment, TicketActivity, TicketStatus, TicketPriority
from django.contrib.auth import get_user_model

User = get_user_model()


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'type']


class UserMiniSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'role']


class AttachmentSerializer(serializers.ModelSerializer):
    uploaded_by = UserMiniSerializer(read_only=True)
    file_url = serializers.SerializerMethodField()

    class Meta:
        model = Attachment
        fields = ['id', 'file', 'file_url', 'uploaded_by', 'uploaded_at']
        read_only_fields = ['uploaded_by', 'uploaded_at']

    def get_file_url(self, obj):
        request = self.context.get('request')
        if obj.file and request:
            return request.build_absolute_uri(obj.file.url)
        return None


class TicketListSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    created_by = UserMiniSerializer(read_only=True)
    assigned_to = UserMiniSerializer(read_only=True)

    class Meta:
        model = Ticket
        fields = [
            'id', 'title', 'category', 'priority', 'status',
            'created_by', 'assigned_to', 'created_at', 'updated_at'
        ]


class TicketDetailSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    created_by = UserMiniSerializer(read_only=True)
    assigned_to = UserMiniSerializer(read_only=True)
    attachments = AttachmentSerializer(many=True, read_only=True)

    class Meta:
        model = Ticket
        fields = [
            'id', 'title', 'description', 'category', 'status', 'priority',
            'created_by', 'assigned_to', 'attachments',
            'created_at', 'updated_at', 'closed_at'
        ]


class CreateTicketSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ticket
        fields = ['title', 'description', 'category', 'priority']

    def create(self, validated_data):
        validated_data['created_by'] = self.context['request'].user
        return super().create(validated_data)


class TicketStatusSerializer(serializers.Serializer):
    status = serializers.ChoiceField(choices=TicketStatus.choices)

    STATUS_TRANSITIONS = {
        'open': ['in_progress', 'closed'],
        'in_progress': ['waiting_for_customer', 'resolved', 'open'],
        'waiting_for_customer': ['in_progress', 'resolved'],
        'resolved': ['closed', 'in_progress'],
        'closed': [],
    }

    def validate_status(self, value):
        ticket = self.context['ticket']
        current = ticket.status
        allowed = self.STATUS_TRANSITIONS.get(current, [])
        if value not in allowed:
            raise serializers.ValidationError(
                f'Cannot change status from "{current}" to "{value}". Allowed: {allowed}'
            )
        return value


class AssignTicketSerializer(serializers.Serializer):
    agent_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.filter(role='agent'),
        source='assigned_to'
    )


class AddAttachmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attachment
        fields = ['file']
