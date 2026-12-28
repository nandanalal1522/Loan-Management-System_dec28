
from rest_framework import serializers
from .models import BackgroundVerification, LoanVerification


class BackgroundVerificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = BackgroundVerification
        fields = '__all__'


class LoanVerificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = LoanVerification
        fields = '__all__'
