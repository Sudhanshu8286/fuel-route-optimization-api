# route_optimizer/serializers.py

from rest_framework import serializers


class RouteOptimizationSerializer(serializers.Serializer):
    start_lat = serializers.FloatField()
    start_lng = serializers.FloatField()

    end_lat = serializers.FloatField()
    end_lng = serializers.FloatField()

    distance_miles = serializers.FloatField()