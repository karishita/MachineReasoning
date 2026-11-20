import json
from pathlib import Path
from datetime import datetime 


def load_itinerary(file_path):

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    # Extract the actual itinerary object
    itinerary_data = data["final_itinerary"]

    return itinerary_data


def extract_activities(itinerary_data):

    activities = []

    # Iterate through every day
    for day_data in itinerary_data["itinerary"]:

        day_number = day_data["day"]
        date = day_data["date"]

        # Extract activities for that day
        for activity in day_data["activities"]:

            activity_info = {
                "activity_id": activity["activity_id"],
                "name": activity["name"],
                "location": activity["location"],
                "day": day_number,
                "date": date,
                "start_time": activity["start_time"],
                "end_time": activity["end_time"],
                "duration_minutes": activity["duration_minutes"],
                "category": activity["category"]
            }

            activities.append(activity_info)

    return activities

def build_activity_lookup(activities):

    activity_by_id = {}
    activity_by_name = {}

    for activity in activities:

        activity_id = activity["activity_id"]
        activity_name = activity["name"].strip().lower()

        activity_by_id[activity_id] = activity

        # Multiple sessions can have the same name.
        activity_by_name.setdefault(activity_name, []).append(activity)

    return activity_by_id, activity_by_name


def convert_to_datetime(activity):

    start_datetime = datetime.strptime(
        f"{activity['date']} {activity['start_time']}",
        "%Y-%m-%d %H:%M"
    )

    end_datetime = datetime.strptime(
        f"{activity['date']} {activity['end_time']}",
        "%Y-%m-%d %H:%M"
    )

    return start_datetime, end_datetime

def calculate_duration(activity):

    start, end = convert_to_datetime(activity)

    duration = (end - start).total_seconds() / 60

    return int(duration)

def convert_to_minutes(time_string):

    hours, minutes = map(int, time_string.split(":"))

    return hours * 60 + minutes


if __name__ == "__main__":

    file_path = "/home/ishita/MachineReasoning/sample_data/itinerary_Paris,_France.json"

    itinerary_data = load_itinerary(file_path)

    activities = extract_activities(itinerary_data)

    print("Total activities:", len(activities))
    activity_by_id, activity_by_name = build_activity_lookup(activities)

    activity = activity_by_id["A3"]

    # Convert the activity's start and end times to datetime objects
    start, end = convert_to_datetime(activity)

    print("Start:", start)
    print("End:", end)

    # Calculate the duration of the activity
    duration = calculate_duration(activity)
    print("Duration:", duration, "minutes")

    print(convert_to_minutes("10:00"))  # 600
    print(convert_to_minutes("12:30"))  # 750
    print(convert_to_minutes("18:00"))  # 1080