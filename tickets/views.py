from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Ticket
from .serializers import (CreateTicketSerializer, TicketListSerializer,TicketDetailSerializer,
    TicketUpdateSerializer, AssignedTicketSerializer, TicketStatusSerializer)
from rest_framework.permissions import IsAuthenticated,IsAdminUser
from rest_framework.generics import ListAPIView
from rest_framework.filters import OrderingFilter,SearchFilter
from .pagination import ListTicketPagination
from rest_framework.throttling import UserRateThrottle
from django.shortcuts import get_object_or_404





class CreateTicketView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = CreateTicketSerializer(data=request.data, many=True)
        if serializer.is_valid():
            serializer.save(created_by=request.user)
            return Response(serializer.data,status=status.HTTP_201_CREATED)

        return Response(serializer.error, status=status.HTTP_404_NOT_FOUND)


class TicketListView(ListAPIView):

    permission_classes = [IsAuthenticated]
    serializer_class = [TicketListSerializer]
    filter_backends = [SearchFilter,OrderingFilter]


    pagination_class = ListTicketPagination
    search_fields = ['title','category','priority','status']
    ordering = ['created_at']

    def get_queryset(self):

        user = self.request.user

        if user.role == 'customer':
            return Ticket.objects.filter.(created_by=user)
        elif user.role == 'agent':
            return Ticket.objects.filter(assigned_to=user)
        elif user.role == 'admin':
            return Ticket.objects.all()




class TicketDetailView(APIView):
    permission_classes = [IsAuthenticated]
    throttle_classes = [UserRateThrottle]

    def get(self, request, id):

        user = request.user

        if user.role == 'customer':
            tickets = get_object_or_404(Ticket, pk=id, created_by=user)

        elif user.role == 'agent':
            tickets = tickets = get_object_or_404(Ticket, pk=id, assigned_to=user)

        elif user.role == 'admin':
            tickets = tickets = get_object_or_404(Ticket, pk=id)

        else:
            return Response({'error': 'permission denied!'}, status=status.HTTP_403_FORBIDDEN)


        serializer = TicketDetailSerializer(tickets, many=True)
        return Response(serializer.data)



class TicketUpdateView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, id):

        user = request.user

        if user.role != 'customer':
            return Response({'error': 'only customers has access to this page!'}, 
                            status=status.HTTP_403_FORBIDDEN)

        ticket = Ticket.objects.filter(pk=id)

        serializer = TicketUpdateSerializer(instance=ticket, data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        return Response(serializer.error, status=status.HTTP_400_BAD_REQUEST)


        
class TicketAssignedView(APIView):

    permission_classes = [IsAuthenticated]


    def patch(self, request, ticket_id):
        user = request.user

        if user.role != 'admin':
            return Response({'error': "you don't have access to this page!"},
                status=status.HTTP_403_FORBIDDEN)

        
        serializer = AssignedTicketSerializer(data=request.data)

        if serializer.is_valid():

            data = serializer.validated_data
            ticket = get_object_or_404(Ticket, pk=ticket_id)
            ticket.assigned_at = data['agent_id']
            ticket.save()
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    


class TicketStatusView(APIView):

    permission_classes = [IsAuthenticated]

    def patch(self, request, ticket_id):

        user = request.user

        if user.role not in ['agent', 'admin']:
            return Response({'error': 'you are not allowed for that'}, status=status.HTTP_403_FORBIDDEN)

        ticket = get_object_or_404(Ticket, pk=ticket_id)
        serializer = TicketStatusSerializer(data=request.data, context={'ticket': ticket})

        if serializer.is_valid():

            if user.role == 'agent':
                if ticket.status == 'closed':
                    return Response({'error': 'this ticket is closed'}, status=status.HTTP_404_NOT_FOUND)
                ticket.status = serializer.validated_data['status']
                ticket.save()
                return Response(serializer.data, status=status.HTTP_202_ACCEPTED)

            if user.role == 'admin':
                ticket.status = serializer.validated_data['status']
                ticket.save()
                return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
                
















        










