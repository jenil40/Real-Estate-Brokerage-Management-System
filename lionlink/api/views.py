from django.conf import settings
from rest_framework import generics, permissions, viewsets
from rest_framework.response import Response
from rest_framework.views import APIView

from core.models import Enquiry
from transactions.models import Transaction
from .serializers import EnquirySerializer, TransactionSerializer


class HealthView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        return Response({"status": "ok", "service": "lionlink"})


class PublicPagesView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        return Response({
            "pages": [
                {"slug": "home", "title": "LionLink", "path": "/"},
                {"slug": "about", "title": "About", "path": "/about/"},
                {"slug": "calculator", "title": "Commission calculator", "path": "/calculator/"},
                {"slug": "enquiry", "title": "Membership enquiry", "path": "/enquiry/"},
            ],
            "platform_fee_percent": settings.LIONLINK_FEE_PERCENT,
        })


class EnquiryCreateView(generics.CreateAPIView):
    queryset = Enquiry.objects.all()
    serializer_class = EnquirySerializer
    permission_classes = [permissions.AllowAny]


class TransactionViewSet(viewsets.ModelViewSet):
    serializer_class = TransactionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        qs = Transaction.objects.all()
        return qs if self.request.user.is_staff else qs.filter(agent=self.request.user)

    def perform_create(self, serializer):
        serializer.save(agent=self.request.user)
