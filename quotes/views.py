
from django.conf import settings
from django.core.mail import EmailMessage
from rest_framework import generics
from rest_framework.throttling import AnonRateThrottle

from .models import QuoteRequest
from .serializers import QuoteRequestSerializer


class QuoteRequestCreateView(generics.CreateAPIView):
    queryset = QuoteRequest.objects.all()
    serializer_class = QuoteRequestSerializer
    throttle_classes = [AnonRateThrottle]

    def perform_create(self, serializer):
        quote = serializer.save()
        self.send_notification(quote)
        self.send_confirmation(quote)

    def send_notification(self, quote):
        subject = f"New quote request from {quote.company}"
        body = (
            "You have a new quote request.\n\n"
            f"Name: {quote.name}\n"
            f"Company: {quote.company}\n"
            f"Email: {quote.email}\n"
            f"Phone: {quote.phone or 'not given'}\n"
            f"Service: {quote.get_event_type_display()}\n"
            f"Event date: {quote.event_date}\n"
            f"Guests: {quote.headcount}\n\n"
            f"Message:\n{quote.message or 'none'}\n"
        )

        try:
            email = EmailMessage(
                subject=subject,
                body=body,
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[settings.QUOTE_NOTIFY_EMAIL],
                reply_to=[quote.email],
            )
            email.send()
        except Exception as error:
            print("Quote saved, but the notification email failed:", error)

    def send_confirmation(self, quote):
        subject = "We received your quote request | EVES2B"
        body = (
            f"Hello {quote.name},\n\n"
            "Thank you for contacting EVES2B. We have received your request "
            "and will get back to you shortly.\n\n"
            "Here is what you sent us:\n"
            f"Service: {quote.get_event_type_display()}\n"
            f"Event date: {quote.event_date}\n"
            f"Guests: {quote.headcount}\n\n"
            "If anything needs changing, just reply to this email.\n\n"
            "EVES2B\n"
        )

        try:
            email = EmailMessage(
                subject=subject,
                body=body,
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[quote.email],
                reply_to=[settings.QUOTE_NOTIFY_EMAIL],
            )
            email.send()
        except Exception as error:
            print("Quote saved, but the confirmation email failed:", error)