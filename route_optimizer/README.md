# Fuel Route Optimization API

A Django REST Framework API that calculates the most cost-effective fuel stops along a truck route using fuel price data and OpenRouteService routing.

---

## Features

* Calculate route distance between two locations
* Estimate total fuel consumption
* Determine required fuel stops based on truck range
* Find the cheapest fuel stations along the route
* Estimate total fuel cost
* REST API built with Django REST Framework
* OpenRouteService integration for route generation
* CSV import command for fuel station data

---

## Tech Stack

* Python 3.10+
* Django
* Django REST Framework
* SQLite
* OpenRouteService API
* Haversine Distance Formula

---

## Project Structure

```text
fuel_optimizer/
│
├── manage.py
├── db.sqlite3
│
├── fuel_optimizer/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
└── route_optimizer/
    ├── models.py
    ├── views.py
    ├── urls.py
    ├── admin.py
    │
    ├── services/
    │   ├── routing_service.py
    │   ├── optimizer.py
    │   └── cost_service.py
    │
    └── management/
        └── commands/
            └── import_fuel_data.py
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd fuel_optimizer
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Configuration

Add your OpenRouteService API Key to settings.py:

```python
ORS_API_KEY = "YOUR_OPENROUTESERVICE_API_KEY"
```

Get a free API key from:

https://openrouteservice.org/

---

## Database Setup

Run migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## Import Fuel Data

Place the fuel price CSV file in the project root directory:

```text
fuel-prices-for-be-assessment.csv
```

Run:

```bash
python manage.py import_fuel_data
```

Verify:

```bash
python manage.py shell
```

```python
from route_optimizer.models import FuelStation

FuelStation.objects.count()
```

---

## Run Server

```bash
python manage.py runserver
```

API URL:

```text
http://127.0.0.1:8000/api/optimize/
```

---

## API Documentation

### GET

Health Check

```http
GET /api/optimize/
```

Response:

```json
{
  "message": "Optimize Route API is running."
}
```

---

### POST

Optimize Route

```http
POST /api/optimize/
```

Request Body:

```json
{
  "start": [-74.0060, 40.7128],
  "destination": [-118.2437, 34.0522]
}
```

Coordinates format:

```text
[longitude, latitude]
```

---

## Sample Response

```json
{
  "trip_summary": {
    "distance_miles": 2793.53,
    "fuel_required_gallons": 279.35,
    "required_stops": 5,
    "estimated_total_cost": 896.07
  },
  "fuel_stops": [
    {
      "truckstop_name": "ACI TRUCK STOP",
      "city": "Columbia",
      "state": "NJ",
      "price": 3.079,
      "latitude": 40.922665,
      "longitude": -75.0900115
    }
  ],
  "route_type": "LineString"
}
```

---

## Fuel Optimization Logic

1. Generate route using OpenRouteService.
2. Calculate total distance.
3. Estimate fuel consumption using truck MPG.
4. Determine required fuel stops based on maximum range.
5. Sample route coordinates.
6. Search nearby fuel stations.
7. Select the cheapest stations along the route.
8. Calculate estimated total fuel cost.

---

## Assumptions

* Truck fuel efficiency: 10 MPG
* Maximum range per tank: 500 miles
* Fuel stations are selected within a configurable search radius
* Fuel prices are imported from the provided assessment dataset

---

## Future Improvements

* Interactive route map visualization
* PostgreSQL support
* Redis caching
* Docker deployment
* Swagger/OpenAPI documentation
* Real-time fuel price updates
* Route optimization based on traffic and elevation

---

## Author

Sudhanshu Dubey

Full Stack Developer | Django | Python | WordPress | React
