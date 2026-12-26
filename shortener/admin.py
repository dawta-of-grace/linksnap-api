from django.contrib import admin
from .models import ShortURL


@admin.register(ShortURL)
class ShortURLAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'original_url',
        'short_code',
        'custom_alias',
        'created_at',
        'is_active',
    )

    list_filter = ('is_active', 'created_at')

    search_fields = (
        'original_url',
        'short_code',
        'custom_alias',
        'user__email',
    )

    readonly_fields = ('created_at',)
# Register your models here.
