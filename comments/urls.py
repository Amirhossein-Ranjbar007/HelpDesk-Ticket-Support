from django.urls import path
from .views import CommentListCreateView, CommentDetailView

app_name = 'comments'

urlpatterns = [
    path('tickets/<int:ticket_id>/comments/', CommentListCreateView.as_view(), name='ticket-comments'),
    path('comments/<int:pk>/', CommentDetailView.as_view(), name='comment-detail'),
]
