from rest_framework import serializers
from .models import ShortURL


class ShortURLSerializer(serializers.ModelSerializer):

    class Meta:
        model = ShortURL

        fields = [
            'id',
            'original_url',
            'short_code',
            'custom_alias',
            'clicks',
            'is_active',
            'expires_at',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'short_code',
            'clicks',
            'created_at',
            'updated_at',
        ]


    def validate_custom_alias(self, value):

        if value:
            if ShortURL.objects.filter(custom_alias=value).exists():
                raise serializers.ValidationError(
                    "This custom alias is already taken. Please choose another one."
                )

        return value