from rest_framework import serializers
from .models import Ticket, Category




class CreateTicketSerializer(serializers.Serializer):

    title = serializers.CharField(max_length=75)
    description = serializers.CharField()
    category = serializers.PrimaryKeyRelatedField(queryset=Category.objects.filter(is_active=True))
    priority = serializers.ChoiceField(choices=Ticket.priority.choices)

    def create(self, validated_data):
        return Ticket.objects.create(**validated_data)
    




class TicketListSerializer(serializers.ModelSerializer):

    class Meta:
        model = Ticket
        fields = ['id','title','category','priority','status','created_at']






class TicketDetailSerializer(serializers.ModelSerializer):

    class Meta:
        model = Ticket
        fields = ['title', 'description', 'category', 'created_by', 'assigned_to', 'priority',
            'status', 'created_at','updated_at']



class TicketUpdateSerializer(serializers.ModelSerializer):

    class Meta:

        model = Ticket

        fields = ['title', 'description', 'category', 'created_by', 'assigned_to', 'priority',
            'status', 'created_at']
        
        read_only_fields = ['assigned_to', 'priority',
            'status', 'created_at']


