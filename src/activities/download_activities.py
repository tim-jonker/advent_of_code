
import argparse
import json
import os
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any

import httpx
from dotenv import load_dotenv


BASE_URL = "https://intervals.icu/api/v1"
OUTPUT_DIR = Path("exports")


class IntervalsClient:
    def __init__(self, athlete_id: str, api_key: str):
        self.athlete_id = athlete_id
        self.client = httpx.Client(
            base_url=BASE_URL,
            auth=("API_KEY", api_key),
            timeout=60.0,
        )

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.client.close()

    def get(
        self,
        endpoint: str,
        params: dict | None = None,
    ) -> Any:
        response = self.client.get(endpoint, params=params)
        response.raise_for_status()
        return response.json()

    def get_activities(self, start: date, end: date) -> list:
        return self.get(
            f"/athlete/{self.athlete_id}/activities",
            params={
                "oldest": start.isoformat(),
                "newest": end.isoformat(),
            },
        )

    def get_activity_details(self, activity_id: str) -> dict:
        return self.get(
            f"/activity/{activity_id}",
            params={"intervals": "true"},
        )

    def get_wellness(self, start: date, end: date) -> list:
        return self.get(
            f"/athlete/{self.athlete_id}/wellness",
            params={
                "oldest": start.isoformat(),
                "newest": end.isoformat(),
            },
        )

    def get_events(self, start: date, end: date) -> list:
        return self.get(
            f"/athlete/{self.athlete_id}/events",
            params={
                "oldest": start.isoformat(),
                "newest": end.isoformat(),
            },
        )

    def get_power_curves(self, start: date, end: date) -> Any:
        return self.get(
            f"/athlete/{self.athlete_id}/power-curves",
            params={
                "type": "Ride",
                "curves": f"r.{start.isoformat()}.{end.isoformat()}",
            },
        )


def export_training_data(
    client: IntervalsClient,
    start: date,
    end: date,
    include_details: bool = False,
) -> Path:
    errors = {}

    def fetch(name, function, *args):
        print(f"Fetching {name}...")
        try:
            return function(*args)
        except (httpx.HTTPError, ValueError) as exc:
            errors[name] = str(exc)
            print(f"Warning: {name}: {exc}")
            return None

    activities = fetch(
        "activities", client.get_activities, start, end
    )

    wellness = fetch(
        "wellness", client.get_wellness, start, end
    )

    events = fetch(
        "events",
        client.get_events,
        start,
        max(end, date.today()) + timedelta(days=14),
    )

    power_curves = fetch(
        "power_curves", client.get_power_curves, start, end
    )

    activity_details = []

    if include_details:
        for activity in activities or []:
            activity_id = activity.get("id")

            if not activity_id:
                continue

            details = fetch(
                f"activity_{activity_id}",
                client.get_activity_details,
                activity_id,
            )

            if details is not None:
                activity_details.append(details)

    data = {
        "metadata": {
            "exported_at": datetime.now().astimezone().isoformat(),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "activity_count": len(activities or []),
            "errors": errors,
        },
        "activities": activities,
        "activity_details": activity_details,
        "wellness": wellness,
        "events": events,
        "power_curves": power_curves,
    }

    OUTPUT_DIR.mkdir(exist_ok=True)

    output_path = OUTPUT_DIR / (
        f"training_{start.isoformat()}_{end.isoformat()}.json"
    )

    output_path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    print(f"\nActivities: {len(activities or [])}")
    print(f"Errors: {len(errors)}")
    print(f"Export saved to: {output_path}")

    return output_path


def main():
    load_dotenv()

    athlete_id = os.environ.get("INTERVALS_ATHLETE_ID")
    api_key = os.environ.get("INTERVALS_API_KEY")

    if not athlete_id or not api_key:
        raise RuntimeError(
            "Missing INTERVALS_ATHLETE_ID or INTERVALS_API_KEY"
        )

    parser = argparse.ArgumentParser(
        description="Export Intervals.icu training data"
    )

    parser.add_argument("--days", type=int, default=90)
    parser.add_argument("--start", type=date.fromisoformat)
    parser.add_argument("--end", type=date.fromisoformat)
    parser.add_argument("--details", action="store_true")

    args = parser.parse_args()

    end = args.end or date.today()
    start = args.start or end - timedelta(days=args.days - 1)

    if args.days < 1 or start > end:
        parser.error("Invalid date range")

    with IntervalsClient(athlete_id, api_key) as client:
        export_training_data(
            client,
            start,
            end,
            include_details=args.details,
        )


if __name__ == "__main__":
    main()
