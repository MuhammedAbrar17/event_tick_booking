from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets, permissions
from .models import Event
from .serializers import EventSerializer

# Custom permission for admin only
class IsAdminUser(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'admin'

class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [IsAdminUser]  # Only admin can CRUD
