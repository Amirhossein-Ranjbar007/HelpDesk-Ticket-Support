from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from tickets.models import Ticket, TicketStatus
from .models import Comment
from .serializers import CommentSerializer, CreateCommentSerializer


class CommentListCreateView(APIView):
    """
    GET  /api/tickets/<ticket_id>/comments/  → لیست کامنت‌های یک تیکت
    POST /api/tickets/<ticket_id>/comments/  → ایجاد کامنت جدید (یا پاسخ)
    """
    permission_classes = [IsAuthenticated]

    def get_ticket(self, ticket_id, user):
        ticket = get_object_or_404(Ticket, pk=ticket_id)

        if user.role == 'customer' and ticket.created_by_id != user.id:
            return None
        if user.role == 'agent' and ticket.assigned_to_id not in [user.id, None]:
            # Agent می‌تواند تیکت‌های تخصیص‌نیافته یا تخصیص‌داده‌شده به خودش را ببیند
            if ticket.assigned_to_id != user.id:
                return None
        return ticket

    def get(self, request, ticket_id):
        ticket = self.get_ticket(ticket_id, request.user)
        if ticket is None:
            return Response({'detail': 'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)

        # فقط کامنت‌های سطح بالا (بدون parent)
        comments = ticket.comments.filter(parent__isnull=True)

        if request.user.role == 'customer':
            comments = comments.filter(is_internal=False)

        serializer = CommentSerializer(comments, many=True, context={'request': request})
        return Response(serializer.data)

    def post(self, request, ticket_id):
        ticket = self.get_ticket(ticket_id, request.user)
        if ticket is None:
            return Response({'detail': 'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)

        serializer = CreateCommentSerializer(
            data=request.data,
            context={'request': request, 'ticket': ticket}
        )
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        comment = serializer.save(
            author=request.user,
            ticket=ticket
        )

        # === منطق تغییر خودکار وضعیت تیکت ===
        if not comment.is_internal:
            if request.user.role in ['agent', 'admin']:
                # Agent جواب عمومی داده → منتظر مشتری
                if ticket.status != TicketStatus.WAITING_FOR_CUSTOMER:
                    ticket.status = TicketStatus.WAITING_FOR_CUSTOMER
                    ticket.save(update_fields=['status', 'updated_at'])
            elif request.user.role == 'customer':
                # مشتری پاسخ داده → دوباره در حال بررسی
                if ticket.status != TicketStatus.IN_PROGRESS:
                    ticket.status = TicketStatus.IN_PROGRESS
                    ticket.save(update_fields=['status', 'updated_at'])

        output = CommentSerializer(comment, context={'request': request})
        return Response(output.data, status=status.HTTP_201_CREATED)


class CommentDetailView(APIView):
    """
    GET    /api/comments/<id>/
    PATCH  /api/comments/<id>/   (فقط نویسنده)
    DELETE /api/comments/<id>/   (نویسنده یا Admin)
    """
    permission_classes = [IsAuthenticated]

    def get_object(self, pk, user):
        comment = get_object_or_404(Comment, pk=pk)

        if user.role == 'customer':
            if comment.is_internal or comment.ticket.created_by_id != user.id:
                return None
        return comment

    def get(self, request, pk):
        comment = self.get_object(pk, request.user)
        if comment is None:
            return Response({'detail': 'Not found or permission denied.'}, status=status.HTTP_404_NOT_FOUND)
        serializer = CommentSerializer(comment, context={'request': request})
        return Response(serializer.data)

    def patch(self, request, pk):
        comment = self.get_object(pk, request.user)
        if comment is None:
            return Response({'detail': 'Not found or permission denied.'}, status=status.HTTP_404_NOT_FOUND)

        if comment.author_id != request.user.id and request.user.role != 'admin':
            return Response({'detail': 'You can only edit your own comments.'}, status=status.HTTP_403_FORBIDDEN)

        serializer = CreateCommentSerializer(
            comment,
            data=request.data,
            partial=True,
            context={'request': request, 'ticket': comment.ticket}
        )
        if serializer.is_valid():
            serializer.save()
            return Response(CommentSerializer(comment, context={'request': request}).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        comment = self.get_object(pk, request.user)
        if comment is None:
            return Response({'detail': 'Not found or permission denied.'}, status=status.HTTP_404_NOT_FOUND)

        if comment.author_id != request.user.id and request.user.role != 'admin':
            return Response({'detail': 'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)

        comment.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
