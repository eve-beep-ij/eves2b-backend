
from django.contrib import admin
from .models import QuoteRequest

@admin.register(QuoteRequest)
class QuoteRequestAdmin(admin.ModelAdmin):
    list_display = ('name', 'company', 'email', 'event_type', 'event_date', 'headcount', 'created_at')
    list_filter = ('event_type', 'event_date', 'created_at')
    search_fields = ('name', 'company', 'email', 'message')
    
    



  