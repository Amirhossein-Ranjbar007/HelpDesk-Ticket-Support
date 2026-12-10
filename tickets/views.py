from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.generics import ListAPIView
from rest_framework.filters import OrderingFilter, SearchFilter
from rest_framework.parsers import MultiPartParser, FormParser
from django.shortcuts import get_object_or_404
from django.utils import timezone

from .models import Ticket, Attachment, TicketActivity, TicketStatus
from .serializers import (
    CreateTicketSerializer, TicketListSerializer, TicketDetailSerializer,
    TicketStatusSerializer, AssignTicketSerializer, AddAttachmentSerializer
)
from .pagination import ListTicketPagination


class CreateTicketView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        if request.user.role not in ['customer', 'admin']:
            return Response({'detail': 'Only customers can create tickets.'}, status=status.HTTP_403_FORBIDDEN)

        serializer = CreateTicketSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            ticket = serializer.save()
            TicketActivity.objects.create(
                ticket=ticket,
                user=request.user,
                activity_type='created',
                new_value=ticket.title
            )
            return Response(
                TicketDetailSerializer(ticket, context={'request': request}).data,
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TicketListView(ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = TicketListSerializer
    filter_backends = [SearchFilter, OrderingFilter]
    pagination_class = ListTicketPagination
    search_fields = ['title', 'description']
    ordering_fields = ['created_at', 'priority', 'status']
    ordering = ['-created_at']

    def get_queryset(self):
        user = self.request.user
        if user.role == 'customer':
            return Ticket.objects.filter(created_by=user).select_related('category', 'created_by', 'assigned_to')
        elif user.role == 'agent':
            return Ticket.objects.filter(assigned_to=user).select_related('category', 'created_by', 'assigned_to')
        elif user.role == 'admin':
            return Ticket.objects.all().select_related('category', 'created_by', 'assigned_to')
        return Ticket.objects.none()


class TicketDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get_ticket(self, pk, user):
        ticket = get_object_or_404(
            Ticket.objects.select_related('category', 'created_by', 'assigned_to').prefetch_related('attachments'),
            pk=pk
        )
        if user.role == 'customer' and ticket.created_by_id != user.id:
            return None
        if user.role == 'agent' and ticket.assigned_to_id != user.id:
            return None
        return ticket

    def get(self, request, id):
        ticket = self.get_ticket(id, request.user)
        if ticket is None:
            return Response({'detail': 'Not found or permission denied.'}, status=status.HTTP_404_NOT_FOUND)
        serializer = TicketDetailSerializer(ticket, context={'request': request})
        return Response(serializer.data)


class TicketStatusView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, id):
        if request.user.role not in ['agent', 'admin']:
            return Response({'detail': 'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)

        ticket = get_object_or_404(Ticket, pk=id)
        if request.user.role == 'agent' and ticket.assigned_to_id != request.user.id:
            return Response({'detail': 'You can only change status of your assigned tickets.'}, status=status.HTTP_403_FORBIDDEN)

        serializer = TicketStatusSerializer(data=request.data, context={'ticket': ticket})
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        old_status = ticket.status
        new_status = serializer.validated_data['status']
        ticket.status = new_status

        if new_status == TicketStatus.CLOSED:
            ticket.closed_at = timezone.now()

        ticket.save()

        TicketActivity.objects.create(
            ticket=ticket,
            user=request.user,
            activity_type='status_changed',
            old_value=old_status,
            new_value=new_status
        )

        return Response({
            'detail': 'Status updated successfully.',
            'old_status': old_status,
            'new_status': new_status
        })


class TicketAssignView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, id):
        if request.user.role not in ['agent', 'admin']:
            return Response({'detail': 'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)

        ticket = get_object_or_404(Ticket, pk=id)
        serializer = AssignTicketSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        old_agent = ticket.assigned_to
        ticket.assigned_to = serializer.validated_data['assigned_to']
        if ticket.status == TicketStatus.OPEN:
            ticket.status = TicketStatus.IN_PROGRESS
        ticket.save()

        TicketActivity.objects.create(
            ticket=ticket,
            user=request.user,
            activity_type='assigned',
            old_value=str(old_agent) if old_agent else '',
            new_value=str(ticket.assigned_to)
        )

        return Response({
            'detail': 'Ticket assigned successfully.',
            'assigned_to': ticket.assigned_to.username
        })


class AddAttachmentView(APIView):
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request, id):
        ticket = get_object_or_404(Ticket, pk=id)

        # دسترسی
        user = request.user
        if user.role == 'customer' and ticket.created_by_id != user.id:
            return Response({'detail': 'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)
        if user.role == 'agent' and ticket.assigned_to_id != user.id:
            return Response({'detail': 'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)

        serializer = AddAttachmentSerializer(data=request.data)
        if serializer.is_valid():
            attachment = serializer.save(ticket=ticket, uploaded_by=user)
            return Response(
                {
                    'id': attachment.id,
                    'file_url': request.build_absolute_uri(attachment.file.url),
                    'uploaded_at': attachment.uploaded_at
                },
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
