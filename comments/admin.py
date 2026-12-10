from django.contrib import admin
from .models import Comment


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['id', 'ticket', 'author', 'is_internal', 'parent', 'created_at']
    list_filter = ['is_internal', 'created_at']
    search_fields = ['text']
    raw_id_fields = ['ticket', 'author', 'parent']
