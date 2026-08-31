import csv

from app import app
from database import db
from models import TouristPlace


CSV_FILE = "data/tourist_places.csv"


def clean_value(value):

    if value is None:
        return None

    value = value.strip()

    if value == "":
        return None

    return value


def parse_float(value):

    value = clean_value(value)

    if value is None:
        return None

    try:
        return float(value)

    except (ValueError, TypeError):
        return None


def parse_int(value):

    value = clean_value(value)

    if value is None:
        return None

    try:
        return int(value)

    except (ValueError, TypeError):
        return None


with app.app_context():

    imported_count = 0
    skipped_count = 0

    # ---------------------------------------------
    # Clear old tourist-place data
    # ---------------------------------------------
    #
    # This removes old sample places and prevents
    # duplicate records when importing the CSV.
    #
    db.session.query(TouristPlace).delete()
    db.session.commit()

    print("Old tourist-place data cleared.")

    # ---------------------------------------------
    # Read CSV
    # ---------------------------------------------

    with open(
        CSV_FILE,
        "r",
        encoding="utf-8-sig"
    ) as file:

        reader = csv.DictReader(file)

        for row_number, row in enumerate(
            reader,
            start=2
        ):

            try:

                name = clean_value(
                    row.get("name")
                )

                city = clean_value(
                    row.get("city")
                )

                description = clean_value(
                    row.get("description")
                )

                entry_fee = parse_float(
                    row.get("entry_fee")
                )

                visit_duration = parse_int(
                    row.get("visit_duration")
                )

                opening_time = clean_value(
                    row.get("opening_time")
                )

                closing_time = clean_value(
                    row.get("closing_time")
                )

                best_time_to_visit = clean_value(
                    row.get("best_time_to_visit")
                )

                sustainability_information = clean_value(
                    row.get(
                        "sustainability_information"
                    )
                )

                category = clean_value(
                    row.get("category")
                )

                latitude = parse_float(
                    row.get("latitude")
                )

                longitude = parse_float(
                    row.get("longitude")
                )

                planner_notes = clean_value(
                    row.get("planner_notes")
                )

                # ---------------------------------
                # Required field validation
                # ---------------------------------

                if not name:

                    print(
                        f"Skipping row {row_number}: "
                        "missing name"
                    )

                    skipped_count += 1
                    continue

                if visit_duration is None:

                    print(
                        f"Skipping row {row_number}: "
                        "invalid visit duration"
                    )

                    skipped_count += 1
                    continue

                if latitude is None:

                    print(
                        f"Skipping row {row_number}: "
                        "invalid latitude"
                    )

                    skipped_count += 1
                    continue

                if longitude is None:

                    print(
                        f"Skipping row {row_number}: "
                        "invalid longitude"
                    )

                    skipped_count += 1
                    continue

                # ---------------------------------
                # Create tourist place
                # ---------------------------------

                place = TouristPlace(

                    name=name,

                    city=city,

                    description=description,

                    entry_fee=entry_fee,

                    visit_duration=visit_duration,

                    opening_time=opening_time,

                    closing_time=closing_time,

                    best_time_to_visit=(
                        best_time_to_visit
                    ),

                    sustainability_information=(
                        sustainability_information
                    ),

                    category=category,

                    latitude=latitude,

                    longitude=longitude,

                    planner_notes=planner_notes
                )

                db.session.add(place)

                imported_count += 1

            except Exception as error:

                print(
                    f"Skipping row {row_number}: "
                    f"{error}"
                )

                skipped_count += 1

    # ---------------------------------------------
    # Commit everything
    # ---------------------------------------------

    db.session.commit()

    print()
    print(
        "Tourist data import completed."
    )

    print(
        f"Imported: {imported_count}"
    )

    print(
        f"Skipped: {skipped_count}"
    )