from utils.file_helper import create_log_dir
from core.geo_calculator import calculate_distance
from core.time_estimator import predict_eta
from datetime import datetime

shipments = [
    {
        "id": "TRK-001",
        "from_lat": 21.0285,
        "from_lon": 105.8542,
        "to_lat": 10.8231,
        "to_lon": 106.6297,
        "depart": "2026-06-10 08:00:00",
        "deadline": "2026-06-11 12:00:00"
    },
]

create_log_dir("logs")

for s in shipments:
    dist = calculate_distance(
        s["from_lat"], s["from_lon"], s["to_lat"], s["to_lon"])
    eta = predict_eta(s["depart"], dist)
    deadline = datetime.strptime(s["deadline"], "%Y-%m-%d %H:%M:%S")
