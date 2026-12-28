from django.shortcuts import render
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Help, FeedbackQuestion, CustomerFeedback
from .serializers import (
    HelpSerializer,
    FeedbackQuestionSerializer,
    CustomerFeedbackSerializer
)


class HelpListView(generics.ListAPIView):
    queryset = Help.objects.all()
    serializer_class = HelpSerializer
    permission_classes = [IsAuthenticated]


class FeedbackQuestionListCreateView(generics.ListCreateAPIView):
    queryset = FeedbackQuestion.objects.all()
    serializer_class = FeedbackQuestionSerializer
    permission_classes = [IsAuthenticated]


class CustomerFeedbackListCreateView(generics.ListCreateAPIView):
    queryset = CustomerFeedback.objects.all()
    serializer_class = CustomerFeedbackSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if self.request.user.is_staff:
            return CustomerFeedback.objects.all()
        return CustomerFeedback.objects.filter(customer=self.request.user)

    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)

