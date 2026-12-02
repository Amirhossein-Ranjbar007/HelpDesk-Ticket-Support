from django.urls import path
from . import views

app_name = 'tickets'

urlpatterns = [

    path('create-tickets/', views.CreateTicketView.as_view(), name='create_tickets'),
    path('list-tickets/', views.TicketListView.as_view(), name='list_tickets'),
    path('detail-tickets/<int:id>/', views.TicketDetailView.as_view(), name='detail_ticket'),
    path('update-ticket/<int:id>/', views.TicketUpdateView.as_view(), name='update_ticket'),
    path('assigned_ticket/<int:id>', views.TicketAssignedView.as_view(), name='assigned_ticket'),
    path('ticket_status/<int:id>/', views.TicketStatusView.as_view(), name='ticket_status'),
]





