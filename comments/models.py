from django.db import models
from django.conf import settings
from tickets.models import Ticket


class Comment(models.Model):
    ticket = models.ForeignKey(
        Ticket,
        on_delete=models.CASCADE,
        related_name='comments'
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='comments'
    )
    # برای کامنت تو در تو (پاسخ به کامنت)
    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='replies'
    )
    text = models.TextField()
    is_internal = models.BooleanField(
        default=False,
        help_text='اگر True باشد فقط Agent و Admin می‌بینند'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f'Comment by {self.author} on Ticket #{self.ticket_id}'

    @property
    def is_reply(self):
        return self.parent is not None
