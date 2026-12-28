from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Profile


class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)

    role = serializers.ChoiceField(
        choices=Profile.ROLE_CHOICES
    )

    phone = serializers.CharField()
    address = serializers.CharField()

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password',
            'role',
            'phone',
            'address'
        ]

    def create(self, validated_data):

        role = validated_data.pop('role')
        phone = validated_data.pop('phone')
        address = validated_data.pop('address')

        user = User.objects.create_user(**validated_data)

        Profile.objects.create(
            user=user,
            role=role,
            phone=phone,
            address=address
        )

        return user