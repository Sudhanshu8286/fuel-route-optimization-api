from math import ceil, radians, sin, cos, sqrt, atan2

from route_optimizer.models import FuelStation


# --------------------------------------------------
# Truck Configuration
# --------------------------------------------------

MAX_RANGE = 500          # Miles per tank
MPG = 10                 # Miles per gallon

EARTH_RADIUS_MILES = 3958.8


# --------------------------------------------------
# Fuel Stop Calculation
# --------------------------------------------------

def get_required_stops(distance_miles):
    """
    Calculate required fuel stops.
    Example:
    1200 miles => 2 stops
    """

    return max(
        0,
        ceil(distance_miles / MAX_RANGE) - 1
    )


# --------------------------------------------------
# Route Sampling
# --------------------------------------------------

def sample_route(route_points):
    """
    Reduce route points for faster searching.
    """

    samples = []

    step = 50

    for i in range(
        0,
        len(route_points),
        step
    ):
        samples.append(route_points[i])

    return samples


# --------------------------------------------------
# Haversine Distance
# --------------------------------------------------

def haversine_distance(
    lat1,
    lon1,
    lat2,
    lon2
):
    """
    Calculate distance between two points
    in miles.
    """

    lat1 = radians(lat1)
    lon1 = radians(lon1)

    lat2 = radians(lat2)
    lon2 = radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        sin(dlat / 2) ** 2
        +
        cos(lat1)
        * cos(lat2)
        * sin(dlon / 2) ** 2
    )

    c = 2 * atan2(
        sqrt(a),
        sqrt(1 - a)
    )

    return EARTH_RADIUS_MILES * c


# --------------------------------------------------
# Nearby Stations
# --------------------------------------------------

def get_nearby_stations(
    lat,
    lng,
    radius=20
):
    """
    Return stations within radius miles.
    """

    stations = FuelStation.objects.filter(
        latitude__isnull=False,
        longitude__isnull=False
    )

    nearby = []

    for station in stations:

        distance = haversine_distance(
            lat,
            lng,
            station.latitude,
            station.longitude
        )

        if distance <= radius:
            nearby.append(station)

    return nearby


# --------------------------------------------------
# Cheapest Nearby Station
# --------------------------------------------------

def nearest_cheapest_station(
    lat,
    lng,
    radius=100
):
    """
    Find cheapest station near route point.
    """

    stations = get_nearby_stations(
        lat,
        lng,
        radius
    )

    if not stations:
        return None

    return min(
        stations,
        key=lambda station: station.retail_price
    )


# --------------------------------------------------
# Fuel Required
# --------------------------------------------------

def calculate_fuel_required(
    distance_miles
):
    """
    Calculate gallons needed.
    """

    return round(
        distance_miles / MPG,
        2
    )


# --------------------------------------------------
# Cost Calculation
# --------------------------------------------------

# def calculate_cost(
#     distance_miles,
#     fuel_stops
# ):
#     """
#     Estimate trip fuel cost.
#     """

#     if not fuel_stops:
#         return 0

#     gallons = calculate_fuel_required(
#         distance_miles
#     )

#     avg_price = (
#         sum(
#             stop.retail_price
#             for stop in fuel_stops
#         )
#         / len(fuel_stops)
#     )

#     return round(
#         gallons * avg_price,
#         2
#     )

def calculate_cost(
    distance_miles,
    fuel_stops
):
    """
    Calculate fuel cost using selected stops.
    """

    if not fuel_stops:
        return 0

    total_gallons = (
        distance_miles / MPG
    )

    gallons_per_stop = (
        total_gallons / len(fuel_stops)
    )

    total_cost = 0

    for stop in fuel_stops:
        total_cost += (
            gallons_per_stop
            * stop.retail_price
        )

    return round(total_cost, 2)


# --------------------------------------------------
# Fuel Stop Optimizer
# --------------------------------------------------

def find_fuel_stops(
    route_coordinates,
    distance_miles
):
    """
    Find cheapest fuel stations
    along route.
    """

    required_stops = get_required_stops(
        distance_miles
    )

    if required_stops == 0:
        return []

    samples = sample_route(
        route_coordinates
    )

    fuel_stops = []

    step = max(
        1,
        len(samples) // required_stops
    )

    for i in range(
        0,
        len(samples),
        step
    ):

        point = samples[i]

        lng = point[0]
        lat = point[1]

        station = nearest_cheapest_station(
            lat,
            lng,
            radius=100
        )

        if station:

            # Prevent duplicates
            already_added = any(
                stop.id == station.id
                for stop in fuel_stops
            )

            if not already_added:
                fuel_stops.append(
                    station
                )

        if len(fuel_stops) >= required_stops:
            break

    return fuel_stops