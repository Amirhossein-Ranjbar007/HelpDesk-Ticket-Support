from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Ticket
from .serializers import CreateTicketSerializer
from rest_framework.permissions import IsAuthenticated,IsAdminUser





class CreateTicketView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = CreateTicketSerializer(data=request.data, many=True)
        if serializer.is_valid():
            serializer.save(created_by=request.user)
            return Response(serializer.data,status=status.HTTP_201_CREATED)

        return Response(serializer.error, status=status.HTTP_404_NOT_FOUND)




        
















