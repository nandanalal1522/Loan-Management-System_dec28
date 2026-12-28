from django.contrib import admin
from .models import BackgroundVerification, LoanVerification

admin.site.register(BackgroundVerification)
admin.site.register(LoanVerification)