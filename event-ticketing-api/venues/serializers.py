
from rest_framework import serializers
from rest_framework.validators import UniqueTogetherValidator

from .models import Venue, Seat


class VenueSerializer(serializers.ModelSerializer):
    class Meta:
        model = Venue
        fields = ["id", "name", "address", "city"]


class SeatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Seat
        fields = ["id", "venue", "row_label", "seat_number"]
        validators = [
            UniqueTogetherValidator(
                queryset=Seat.objects.all(),
                fields=["venue", "row_label", "seat_number"],
                message="This seat location already exists at this venue.",
            )
        ]
