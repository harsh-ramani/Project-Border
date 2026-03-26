import pandas as pd, numpy as np, random, os
from datetime import datetime, timedelta

# Configuration
output_path = os.path.join(os.path.dirname(__file__), 'border_dataset.csv')
start_date = datetime(2019, 1, 1)  # >5 years ago from 2026
end_date = datetime(2026, 3, 25)
num_records = 100000  # Adjust as needed for richer data

hotspots = [
    ('US-Mexico', '🇺🇸 USA'),
    ('Ukraine-Russia', '🇺🇦 Ukraine'),
    ('India-Pakistan', '🇮🇳 India'),
    ('Syria-Turkey', '🇹🇷 Turkey'),
    ('Greece-Turkey', '🇬🇷 Greece'),
    ('Belarus-Poland', '🇵🇱 Poland'),
    ('Iran-Afghanistan', '🇮🇷 Iran'),
    ('South China Sea', '🇨🇳 China'),
    ('Libya-Tunisia', '🇹🇳 Tunisia'),
    ('Yemen-Saudi', '🇸🇦 Saudi Arabia')
]

lat_lon = {
    'US-Mexico': (29.0, -105.0),
    'Ukraine-Russia': (49.0, 35.0),
    'India-Pakistan': (32.0, 75.0),
    'Syria-Turkey': (36.5, 38.0),
    'Greece-Turkey': (40.5, 26.0),
    'Belarus-Poland': (52.5, 23.0),
    'Iran-Afghanistan': (32.0, 61.0),
    'South China Sea': (15.0, 115.0),
    'Libya-Tunisia': (32.0, 12.0),
    'Yemen-Saudi': (17.0, 52.0)
}

weather_options = [0, 1, 2, 3]  # 0=Clear,1=Cloudy,2=Rain,3=Storm
months = [6,7,8,9]  # Summer months used in original data

rows = []
for _ in range(num_records):
    hotspot, country = random.choice(hotspots)
    base_lat, base_lon = lat_lon[hotspot]
    lat = base_lat + np.random.normal(0, 0.15)
    lon = base_lon + np.random.normal(0, 0.2)
    hour = random.choice(list(range(24)))
    is_night = 1 if hour >= 20 or hour <= 6 else 0
    is_weekend = random.choice([0, 1])
    weather = random.choice(weather_options)
    month = random.choice(months)
    day_of_week = random.randint(0,6)
    # Intrusion label with 50% chance
    is_intrusion = random.choice([0,1])
    # Risk score correlated with intrusion (higher risk when intrusion)
    risk_score = np.clip(np.random.normal(0.5 if is_intrusion else 0.3, 0.15), 0, 1)
    # Random timestamp within range
    delta = end_date - start_date
    random_seconds = random.randint(0, int(delta.total_seconds()))
    timestamp = start_date + timedelta(seconds=random_seconds)
    rows.append([
        hotspot, country, lat, lon, hour, is_intrusion,
        round(risk_score, 3), is_night, is_weekend, weather,
        month, day_of_week, timestamp.strftime('%Y-%m-%d %H:%M:%S')
    ])

cols = ['Hotspot','Country','Latitude','Longitude','Hour','Is_Intrusion','Risk_Score','Is_Night','Is_Weekend','Weather','Month','DayOfWeek','Timestamp']
df = pd.DataFrame(rows, columns=cols)
df.to_csv(output_path, index=False)
print(f"Generated {len(df)} rows to {output_path}")
