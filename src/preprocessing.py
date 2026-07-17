import csv
from pathlib import Path

INPUT_FILE = Path("data/houses.csv")
OUTPUT_FILE = Path("data/processed_houses.csv")


def read_houses(file_path):
    with file_path.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def preprocess(rows):
    processed_rows = []

    for row in rows:
        area_sqft = int(row["area_sqft"])
        bedrooms = int(row["bedrooms"])
        age_years = int(row["age_years"])
        price = int(row["price"])

        processed_rows.append(
            {
                "house_id": row["house_id"],
                "area_sqft": area_sqft,
                "bedrooms": bedrooms,
                "age_years": age_years,
                "price": price,
                "price_per_sqft": round(price / area_sqft, 2),
            }
        )

    return processed_rows


def write_houses(rows, file_path):
    fieldnames = [
        "house_id",
        "area_sqft",
        "bedrooms",
        "age_years",
        "price",
        "price_per_sqft",
    ]

    with file_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main():
    houses = read_houses(INPUT_FILE)
    processed_houses = preprocess(houses)
    write_houses(processed_houses, OUTPUT_FILE)

    print(f"Input file: {INPUT_FILE}")
    print(f"Number of houses: {len(processed_houses)}")
    print(f"Output file: {OUTPUT_FILE}")
    print()
    print("Processed records:")

    for house in processed_houses:
        print(house)


if __name__ == "__main__":
    main()