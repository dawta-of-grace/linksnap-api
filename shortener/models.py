from django.conf import settings
from django.db import models
from .utils import generate_short_code


class ShortURL(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='short_urls'
    )

    original_url = models.URLField(max_length=2048)

    short_code = models.CharField(
        max_length=20,
        unique=True,
        blank=True,
        null=True
    )

    custom_alias = models.SlugField(
        max_length=50,
        unique=True,
        null=True,
        blank=True
    )

    clicks = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    is_active = models.BooleanField(default=True)

    expires_at = models.DateTimeField(null=True,blank=True)

    
    def save(self, *args, **kwargs):
        if not self.custom_alias and not self.short_code:
            while True:
                code = generate_short_code()

                code_exists = (
                    ShortURL.objects.filter(short_code=code).exists()
                    or ShortURL.objects.filter(custom_alias=code).exists()
                )

                if not code_exists:
                    self.short_code = code
                    break

        super().save(*args, **kwargs)

    

    def __str__(self):
        return self.custom_alias or self.short_code
