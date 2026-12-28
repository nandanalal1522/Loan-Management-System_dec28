
from django.urls import path
from .views import (
    BackgroundVerificationListCreateView,
    LoanVerificationListCreateView,
    BackgroundVerificationUpdateView,
    LoanVerificationUpdateView
)

urlpatterns = [
    path('background/', BackgroundVerificationListCreateView.as_view()),
    path('background/<int:pk>/', BackgroundVerificationUpdateView.as_view()),

    path('loan/', LoanVerificationListCreateView.as_view()),
    path('loan/<int:pk>/', LoanVerificationUpdateView.as_view()),
]
