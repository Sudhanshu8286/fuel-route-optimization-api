import requests
from django.conf import settings


def get_route(start, destination):

    url = (
        "https://api.openrouteservice.org/"
        "v2/directions/driving-car/geojson"
    )

    headers = {
        "Authorization": settings.ORS_API_KEY,
        "Content-Type": "application/json"
    }

    body = {
        "coordinates": [
            start,
            destination
        ]
    }

    response = requests.post(
        url,
        json=body,
        headers=headers,
        timeout=30
    )

    response.raise_for_status()

    return response.json()