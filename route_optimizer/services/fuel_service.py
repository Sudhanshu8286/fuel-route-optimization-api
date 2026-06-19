from route_optimizer.models import FuelStation


class FuelService:

    @staticmethod
    def get_all_stations():
        return FuelStation.objects.all()

    @staticmethod
    def get_station_by_city(city):
        return FuelStation.objects.filter(
            city__icontains=city
        )

    @staticmethod
    def get_cheapest_station(city):
        return FuelStation.objects.filter(
            city__icontains=city
        ).order_by('retail_price').first()