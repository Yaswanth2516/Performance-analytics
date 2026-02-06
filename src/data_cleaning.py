import pandas as pd

# Load raw datasets
races = pd.read_csv("data/raw/races.csv")
drivers = pd.read_csv("data/raw/drivers.csv")
constructors = pd.read_csv("data/raw/constructors.csv")
results = pd.read_csv("data/raw/results.csv")

# Handle missing values
results.fillna(0, inplace=True)

# Standardize constructor names
constructors["name"] = constructors["name"].str.upper()

# Merge datasets
merged = results.merge(races, on="raceId", how="left") \
                .merge(drivers, on="driverId", how="left") \
                .merge(constructors, on="constructorId", how="left")

# Select useful columns
final_df = merged[
    ["year", "round", "name_x", "forename", "surname",
     "name_y", "position", "points", "laps"]
]

# Rename columns
final_df.columns = [
    "season",
    "round",
    "race_name",
    "driver_first_name",
    "driver_last_name",
    "constructor",
    "position",
    "points",
    "laps"
]

# Save cleaned data
final_df.to_csv("data/processed/f1_cleaned_data.csv", index=False)

print("Cleaned Formula 1 dataset saved successfully.")