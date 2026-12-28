from django.shortcuts import render

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import BackgroundVerification, LoanVerification
from .serializers import (
    BackgroundVerificationSerializer,
    LoanVerificationSerializer
)


class BackgroundVerificationListCreateView(generics.ListCreateAPIView):
    queryset = BackgroundVerification.objects.all()
    serializer_class = BackgroundVerificationSerializer
    permission_classes = [IsAuthenticated]


class LoanVerificationListCreateView(generics.ListCreateAPIView):
    queryset = LoanVerification.objects.all()
    serializer_class = LoanVerificationSerializer
    permission_classes = [IsAuthenticated]


class BackgroundVerificationUpdateView(generics.RetrieveUpdateAPIView):
    queryset = BackgroundVerification.objects.all()
    serializer_class = BackgroundVerificationSerializer
    permission_classes = [IsAuthenticated]


class LoanVerificationUpdateView(generics.RetrieveUpdateAPIView):
    queryset = LoanVerification.objects.all()
    serializer_class = LoanVerificationSerializer
    permission_classes = [IsAuthenticated]

