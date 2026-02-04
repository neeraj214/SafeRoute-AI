import requests
import datetime
import time

BASE_URL = "http://127.0.0.1:8001/api/v1"

def test_flow():
    print("1. Creating User...")
    user_payload = {"name": "Neeraj"}
    r = requests.post(f"{BASE_URL}/users/", json=user_payload)
    if r.status_code != 200:
        print("Failed to create user:", r.text)
        return
    user_id = r.json()["id"]
    print(f"User Created: {user_id}")

    print("\n2. Setting Config...")
    config_payload = {
        "user_id": user_id,
        "start_lat": 12.9716, "start_lon": 77.5946, "start_name": "Home", # Bangalore
        "end_lat": 12.9352, "end_lon": 77.6245, "end_name": "College",    # Koramangala
        "geofence_radius": 500.0
    }
    r = requests.post(f"{BASE_URL}/config/", json=config_payload)
    print("Config Set:", r.status_code)

    print("\n3. Starting Journey (A_TO_B)...")
    journey_payload = {
        "user_id": user_id,
        "journey_type": "A_TO_B"
    }
    r = requests.post(f"{BASE_URL}/journey/start", json=journey_payload)
    journey_id = r.json()["id"]
    print(f"Journey Started: {journey_id}")

    print("\n4. Updating Location (Midway)...")
    # Somewhere in between
    loc_payload = {
        "journey_id": journey_id,
        "lat": 12.95, "lon": 77.61, # Midway
        "speed": 40.0,
        "timestamp": datetime.datetime.utcnow().isoformat()
    }
    r = requests.post(f"{BASE_URL}/journey/update", json=loc_payload)
    print("Update Response:", r.json())

    print("\n5. Updating Location (Arrival)...")
    # At destination
    loc_payload = {
        "journey_id": journey_id,
        "lat": 12.9353, "lon": 77.6244, # Near College
        "speed": 10.0,
        "timestamp": datetime.datetime.utcnow().isoformat()
    }
    r = requests.post(f"{BASE_URL}/journey/update", json=loc_payload)
    print("Arrival Response:", r.json())

if __name__ == "__main__":
    try:
        test_flow()
    except Exception as e:
        print(f"Test failed: {e}")
