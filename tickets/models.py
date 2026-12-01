from django.db import models
from users.models import User




class CategoryType(models.TextChoices):

    TECHNICAL = 'technical', 'Technical'
    ACCOUNTS = 'account', 'Account'
    PAYMENTS = 'payment', 'Payment'
    COMPLAINS_REPORT = 'complain', 'Complain'
    REQUEST = 'request', 'Request'
    GENERAL = 'general', 'General'




class Category(models.Model):

    name = models.CharField(max_length=100)
    type = models.CharField(max_length=17, choices=CategoryType.choices, default=CategoryType.GENERAL)
    is_active = models.BooleanField(default=True)




class TicketStatus(models.TextChoices):

    OPEN = 'open', 'Open'
    IN_PROGRESS = 'in_progress', 'In_progress'
    WATINH_FOR_CUSTOMER = 'wating_for_customer', 'Wating_for_customer'
    RESOLVED = 'resolved', 'Resolved'
    CLOSED = 'closed', 'Closed'



class TicketPriority(models.TextChoices):

    LOW = 'low', 'LOW'
    MEDIUM = 'medium', 'Medium'
    HIGH = 'high', 'High',
    URGENT = 'urgent', 'Urgent'



class Ticket(models.Model):

    title = models.CharField(max_length=75)
    description = models.TextField()
    Category = models.ForeignKey(Category, on_delete=models.CASCADE(), related_name='category')
    status = models.CharField(max_length=20, choices=TicketStatus.choices, default=TicketStatus.OPEN)
    priority = models.CharField(max_length=10, choices=TicketPriority.choices, default=TicketPriority.LOW)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE(), related_name='created')
    assigned_at = models.ForeignKey(User,  on_delete=models.CASCADE(), related_name='assigned', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    closed_at = models.DateTimeField(auto_now=True)



class Attachment(models.Model):

    ticket = models.ForeignKey(Ticket, on_delete=models.CASCADE(), related_name='ticket')
    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE(), related_name='user')
    file = models.ImageField(upload_to='attachment_ticket')
    uploaded_at = models.DateTimeField(auto_now_add=True)




