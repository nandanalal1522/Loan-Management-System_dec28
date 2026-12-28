
from django.urls import path
from .views import (
    HelpListView,
    FeedbackQuestionListCreateView,
    CustomerFeedbackListCreateView
)

urlpatterns = [
    path('help/', HelpListView.as_view(), name='help-list'),
    path('questions/', FeedbackQuestionListCreateView.as_view(), name='feedback-questions'),
    path('feedback/', CustomerFeedbackListCreateView.as_view(), name='customer-feedback'),
]
