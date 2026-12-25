from pathlib import Path
import pandas as pd
import holidays

# Années à couvrir (ajoute 2023 si tu télécharges aussi 2023)
years = [2024]

# Jours fériés fédéraux US + État de New York
us_ny = holidays.US(state="NY", years=years)

rows = [
    {
        "date": pd.Timestamp(d).strftime("%Y-%m-%d"),
        "holiday_name": name,
        "is_holiday": 1,
    }
    for d, name in sorted(us_ny.items())
]

df = pd.DataFrame(rows).drop_duplicates(subset=["date"]).sort_values("date")

out = Path("data/raw/holidays_nyc_2024.csv")
out.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(out, index=False)

print(f"Fichier créé : {out} ({len(df)} jours fériés)")
print(df.to_string(index=False))