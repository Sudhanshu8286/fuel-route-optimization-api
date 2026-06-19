from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .services.routing_service import get_route
from .services.optimizer import (
    calculate_fuel_required,
    calculate_cost,
    get_required_stops,
    find_fuel_stops
)


class OptimizeRouteAPIView(APIView):

    def get(self, request):
        return Response({
            "message": "Optimize Route API is running.",
            "sample_request": {
                "start": [-74.0060, 40.7128],
                "destination": [-118.2437, 34.0522]
            }
        })

    def post(self, request):

        print("REQUEST DATA:", request.data)

        try:

            start = request.data.get("start")
            destination = request.data.get("destination")

            # Validation
            if not start:
                return Response(
                    {"error": "start is required"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            if not destination:
                return Response(
                    {"error": "destination is required"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            if not isinstance(start, list) or len(start) != 2:
                return Response(
                    {
                        "error": (
                            "start must be "
                            "[longitude, latitude]"
                        )
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

            if not isinstance(destination, list) or len(destination) != 2:
                return Response(
                    {
                        "error": (
                            "destination must be "
                            "[longitude, latitude]"
                        )
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

            # Get Route
            route = get_route(
                start,
                destination
            )

            if not route.get("features"):
                return Response(
                    {"error": "No route found"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            feature = route["features"][0]

            summary = feature["properties"]["summary"]

            distance_meters = summary["distance"]

            distance_miles = round(
                distance_meters * 0.000621371,
                2
            )

            coordinates = (
                feature["geometry"]["coordinates"]
            )

            # Fuel Calculations
            fuel_required = calculate_fuel_required(
                distance_miles
            )

            required_stops = get_required_stops(
                distance_miles
            )

            fuel_stops = find_fuel_stops(
                coordinates,
                distance_miles
            )

            estimated_cost = calculate_cost(
                distance_miles,
                fuel_stops
            )

            # Format Stops
            fuel_stop_data = []

            for stop in fuel_stops:

                fuel_stop_data.append({
                    "truckstop_name": stop.truckstop_name,
                    "city": stop.city,
                    "state": stop.state,
                    "price": round(
                        stop.retail_price,
                        3
                    ),
                    "latitude": stop.latitude,
                    "longitude": stop.longitude
                })

            # Final Response
            response_data = {

                "trip_summary": {
                    "distance_miles": distance_miles,
                    "fuel_required_gallons": fuel_required,
                    "required_stops": required_stops,
                    "estimated_total_cost": estimated_cost
                },

                "fuel_stops": fuel_stop_data,

                "route_geojson": feature["geometry"]
            }

            return Response(
                response_data,
                status=status.HTTP_200_OK
            )

        except Exception as e:

            return Response(
                {
                    "error": str(e)
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )