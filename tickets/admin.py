from django.contrib import admin
from .models import Category, Ticket, Attachment, TicketActivity


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'type', 'is_active']
    list_filter = ['type', 'is_active']
    search_fields = ['name']


class AttachmentInline(admin.TabularInline):
    model = Attachment
    extra = 0
    readonly_fields = ['uploaded_by', 'uploaded_at']


class TicketActivityInline(admin.TabularInline):
    model = TicketActivity
    extra = 0
    readonly_fields = ['user', 'activity_type', 'old_value', 'new_value', 'created_at']
    can_delete = False


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'status', 'priority', 'created_by', 'assigned_to', 'created_at']
    list_filter = ['status', 'priority', 'category']
    search_fields = ['title', 'description']
    raw_id_fields = ['created_by', 'assigned_to']
    inlines = [AttachmentInline, TicketActivityInline]
    readonly_fields = ['created_at', 'updated_at', 'closed_at']


@admin.register(Attachment)
class AttachmentAdmin(admin.ModelAdmin):
    list_display = ['id', 'ticket', 'uploaded_by', 'uploaded_at']
    raw_id_fields = ['ticket', 'uploaded_by']


@admin.register(TicketActivity)
class TicketActivityAdmin(admin.ModelAdmin):
    list_display = ['id', 'ticket', 'activity_type', 'user', 'created_at']
    list_filter = ['activity_type']
    readonly_fields = ['ticket', 'user', 'activity_type', 'old_value', 'new_value', 'created_at']
