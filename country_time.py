from datetime import datetime
from zoneinfo import ZoneInfo

def lambda_handler(event, context):

    time_zones = {
        "india": "Asia/Kolkata",
        "singapore": "Asia/Singapore",
        "australia": "Australia/Sydney",
        "new york usa": "America/New_York"
    }

    country = event["country"].lower()

    if country not in time_zones:
        return {"error": "Unsupported location"}

    local_time = datetime.now(
        ZoneInfo(time_zones[country])
    )

    return {
        "location": country.title(),
        "current_time": local_time.strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    }