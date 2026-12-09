
from rest_framework import serializers
from .models import QuoteRequest

class QuoteRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuoteRequest
        fields = [
            'id',
            'name',
            'company',
            'email',
            'phone',
            'event_type',
            'event_date',
            'headcount',
            'message',
            'created_at'
        ]


   