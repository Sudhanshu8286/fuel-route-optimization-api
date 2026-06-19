# route_optimizer/services/cost_service.py

from decimal import Decimal


class CostService:
    """
    Handles fuel cost calculations.
    """

    @staticmethod
    def calculate_fuel_cost(distance_km, mileage_kmpl, fuel_price):
        """
        Calculate fuel cost for a given distance.

        Formula:
        Fuel Needed = Distance / Mileage
        Cost = Fuel Needed * Fuel Price
        """

        if mileage_kmpl <= 0:
            raise ValueError("Mileage must be greater than zero")

        fuel_needed = Decimal(str(distance_km)) / Decimal(str(mileage_kmpl))
        total_cost = fuel_needed * Decimal(str(fuel_price))

        return {
            "distance_km": round(float(distance_km), 2),
            "fuel_needed_liters": round(float(fuel_needed), 2),
            "fuel_price_per_liter": round(float(fuel_price), 2),
            "total_cost": round(float(total_cost), 2),
        }

    @staticmethod
    def calculate_route_cost(distance_km, mileage_kmpl, fuel_stops):
        """
        Calculate route cost based on multiple fuel stops.

        fuel_stops = [
            {
                "city": "Mumbai",
                "fuel_price": 102.5,
                "distance": 150
            },
            ...
        ]
        """

        total_cost = 0

        for stop in fuel_stops:
            stop_distance = stop["distance"]
            fuel_price = stop["fuel_price"]

            fuel_needed = stop_distance / mileage_kmpl
            cost = fuel_needed * fuel_price

            total_cost += cost

        return round(total_cost, 2)