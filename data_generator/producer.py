from kafka import KafkaProducer

from faker import Faker

import json
import uuid
import random
import time

fake = Faker()

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda x: json.dumps(x).encode("utf-8")
)

cities = [
    "Hyderabad",
    "Bangalore",
    "Chennai",
    "Mumbai",
    "Delhi"
]

while True:

    distance = round(random.uniform(2, 30), 2)

    surge = round(random.uniform(1.0, 2.5), 1)

    ride = {

        "ride_id": str(uuid.uuid4()),

        "rider_id": random.randint(1000, 9999),

        "driver_id": random.randint(500, 999),

        "pickup_city": random.choice(cities),

        "distance_km": distance,

        "surge_multiplier": surge,

        "fare": round(distance * 18 * surge, 2),

        "rating": round(random.uniform(3.5, 5.0), 1),

        "pickup_time": fake.iso8601()
    }

    producer.send("rides", ride)

    print(ride)

    time.sleep(2)
