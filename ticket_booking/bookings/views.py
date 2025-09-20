from django.shortcuts import render
from rest_framework.permissions import BasePermission
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from django.db import transaction
from .models import Booking, Event
from .serializers import BookingSerializer
from .task import send_booking_confirmation_email


class IsAdminOrOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.user.role == "admin" or obj.user == request.user
    

class BookingListCreateView(generics.ListCreateAPIView):
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == "admin":
            return Booking.objects.all()
        return Booking.objects.filter(user=user)

    @transaction.atomic
    def perform_create(self, serializer):
        user = self.request.user
        event = serializer.validated_data["event"]
        seats_booked = serializer.validated_data["seats_booked"]

        if event.available_seats < seats_booked:
            raise ValueError("Not enough seats available.")

        event.available_seats -= seats_booked
        event.save()

        if user.role == "admin":
           booking = serializer.save()
        else:
            booking=serializer.save(user=user)

        send_booking_confirmation_email.delay(
            booking.user.email,
            booking.event.title,
            booking.seats_booked
        )


class BookingDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated, IsAdminOrOwner]

    def perform_update(self, serializer):
        instance = self.get_object()
        old_seats = instance.seats_booked
        new_seats = serializer.validated_data.get("seats_booked", old_seats)

        if new_seats != old_seats:
            diff = new_seats - old_seats
            if instance.event.available_seats - diff < 0:
                raise ValueError("Not enough seats available.")
            instance.event.available_seats -= diff
            instance.event.save()

        serializer.save()

    def perform_destroy(self, instance):
        # Return seats on cancellation
        instance.event.available_seats += instance.seats_booked
        instance.event.save()
        instance.delete()
