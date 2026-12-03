from rest_framework import serializers
from .models import Ticket, Category, Attachment
from users.models import User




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




class AssignedTicketSerializer(serializers.Serializer):

    agent_id = serializers.PrimaryKeyRelatedField(queryset=User.objects.filter(role='agent'))



status_transition = {
    'open': ['in_progress'],
    'in_progress': ['waiting_for_customer', 'resolved'],
    'waiting_for_customers': ['in_progress', 'resolved'],
    'resolved': ['closed', 'in_progress'],
    'closed': [],
}


class TicketStatusSerializer(serializers.Serializer):

    status = serializers.ChoiceField(choices=Ticket.status.choices)

    def validate_status(self, value):
        ticket = self.context['ticket']

        current_status = ticket.status

        allowed_statuses = status_transition[current_status]

        if value in allowed_statuses:
            return value

        else:
            raise serializers.ValidationError('you can not apply this changes!')




class AddAttachmentSerializer(serializers.ModelSerializer):

    ticket = serializers.PrimaryKeyRelatedField()

    class Meta:
        model = Attachment
        fields = []
    








