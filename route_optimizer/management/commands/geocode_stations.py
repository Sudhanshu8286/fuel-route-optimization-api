from django.core.management.base import BaseCommand
from geopy.geocoders import Nominatim
from geopy.extra.rate_limiter import RateLimiter

from route_optimizer.models import FuelStation


class Command(BaseCommand):

    help = "Geocode fuel stations"

    def handle(self, *args, **kwargs):

        geolocator = Nominatim(
            user_agent="fuel_optimizer"
        )

        geocode = RateLimiter(
            geolocator.geocode,
            min_delay_seconds=1
        )

        stations = FuelStation.objects.filter(
            latitude__isnull=True
        )

        total = stations.count()

        success_count = 0
        failed_count = 0

        print(f"\nFound {total} stations to geocode\n")

        for idx, station in enumerate(
            stations,
            start=1
        ):

            searches = [
                # Best chance for truck stops
                f"{station.truckstop_name}, {station.city}, {station.state}, USA",

                # Try exit address
                f"{station.address}, {station.city}, {station.state}, USA",

                # # City fallback
                # f"{station.city}, {station.state}, USA",
            ]

            try:

                location = None

                for query in searches:

                    location = geocode(query)

                    if location:
                        break

                if location:

                    station.latitude = location.latitude
                    station.longitude = location.longitude

                    station.save(
                        update_fields=[
                            "latitude",
                            "longitude"
                        ]
                    )

                    success_count += 1

                    print(
                        f"[{idx}/{total}] OK | "
                        f"{station.truckstop_name} | "
                        f"{location.latitude}, "
                        f"{location.longitude}"
                    )

                else:

                    failed_count += 1

                    print(
                        f"[{idx}/{total}] NOT FOUND | "
                        f"{station.truckstop_name} | "
                        f"{station.city}, {station.state}"
                    )

            except Exception as e:

                failed_count += 1

                print(
                    f"[{idx}/{total}] ERROR | "
                    f"{station.truckstop_name} | "
                    f"{str(e)}"
                )

        print("\n" + "=" * 60)
        print("GEOCODING COMPLETE")
        print("=" * 60)
        print(f"Success : {success_count}")
        print(f"Failed  : {failed_count}")

        remaining = FuelStation.objects.filter(
            latitude__isnull=True
        ).count()

        print(f"Remaining without coordinates : {remaining}")
        print("=" * 60)