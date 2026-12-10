from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.CreateTicketView.as_view(), name='create_ticket'),
    path('', views.TicketListView.as_view(), name='ticket_list'),
    path('<int:id>/', views.TicketDetailView.as_view(), name='ticket_detail'),
    path('<int:id>/status/', views.TicketStatusView.as_view(), name='ticket_status'),
    path('<int:id>/assign/', views.TicketAssignView.as_view(), name='ticket_assign'),
    path('<int:id>/attachments/', views.AddAttachmentView.as_view(), name='ticket_attachments'),
]
