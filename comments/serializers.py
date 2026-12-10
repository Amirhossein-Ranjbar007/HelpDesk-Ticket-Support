from rest_framework import serializers
from .models import Comment
from django.contrib.auth import get_user_model

User = get_user_model()


class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'role']


class ReplySerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = [
            'id', 'author', 'text', 'is_internal',
            'created_at', 'updated_at'
        ]


class CommentSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)
    replies = serializers.SerializerMethodField()

    class Meta:
        model = Comment
        fields = [
            'id', 'ticket', 'author', 'parent', 'text',
            'is_internal', 'replies', 'created_at', 'updated_at'
        ]
        read_only_fields = ['author', 'ticket']

    def get_replies(self, obj):
        # فقط پاسخ‌های مستقیم را برمی‌گرداند
        replies = obj.replies.all()
        # اگر کاربر مشتری باشد، کامنت‌های داخلی را فیلتر کن
        request = self.context.get('request')
        if request and hasattr(request.user, 'role') and request.user.role == 'customer':
            replies = replies.filter(is_internal=False)
        return ReplySerializer(replies, many=True, context=self.context).data


class CreateCommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['text', 'is_internal', 'parent']

    def validate_parent(self, value):
        if value is None:
            return value
        ticket = self.context.get('ticket')
        if value.ticket_id != ticket.id:
            raise serializers.ValidationError('Parent comment must belong to the same ticket.')
        return value

    def validate_is_internal(self, value):
        request = self.context.get('request')
        if value and request.user.role == 'customer':
            raise serializers.ValidationError('Customers cannot create internal comments.')
        return value
