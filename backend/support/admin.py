from django.contrib import admin
from .models import Help, FeedbackQuestion, CustomerFeedback

admin.site.register(Help)
admin.site.register(FeedbackQuestion)
admin.site.register(CustomerFeedback)