
from django.urls import path
from .views import LoanCreateView

urlpatterns = [
    path('apply/', LoanCreateView.as_view(), name='loan-apply'),
]
