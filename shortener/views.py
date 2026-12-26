from django.utils import timezone
from django.shortcuts import get_object_or_404, redirect
from .models import ShortURL
from django.http import HttpResponse
from django.db import models
from rest_framework import viewsets, permissions
from .serializers import ShortURLSerializer
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend

def redirect_url(request, code):
    link = get_object_or_404(
        ShortURL,
        models.Q(custom_alias=code) | models.Q(short_code=code),
        is_active=True
    )
    if link.expires_at and link.expires_at <= timezone.now():
        return HttpResponse("This shortened URL has expired.", status=410)

    link.clicks += 1
    link.save(update_fields=['clicks'])

    return redirect(link.original_url)



class ShortURLViewSet(viewsets.ModelViewSet):

    serializer_class = ShortURLSerializer

    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter]

    filterset_fields = ['is_active', 'expires_at']

    search_fields = [
        'custom_alias',
        'short_code',
        'original_url',
    ]

    def get_queryset(self):
        return ShortURL.objects.filter( user=self.request.user).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
# Create your views here.
