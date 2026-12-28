
from django.db import models
from django.contrib.auth.models import User


class Help(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.title


class FeedbackQuestion(models.Model):
    question = models.CharField(max_length=500)

    def __str__(self):
        return self.question


class CustomerFeedback(models.Model):
    customer = models.ForeignKey(User, on_delete=models.CASCADE)
    question = models.ForeignKey(
        FeedbackQuestion,
        on_delete=models.CASCADE
    )
    answer = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer.username} - {self.question}"
