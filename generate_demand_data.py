import numpy as np, pandas as pd

np.random.seed(42)
start = pd.Timestamp("2023-01-01")
n_days = 730  # 2 years of daily data
dates = pd.date_range(start, periods=n_days, freq="D")

t = np.arange(n_days)
# base level + slow upward trend (business growth)
trend = 250 + 0.15 * t
# weekly seasonality (higher on weekends for a retail SKU)
dow = dates.dayofweek
weekly = 30 * np.sin(2*np.pi*(dow)/7) + 15*(dow>=5)
# yearly seasonality (peak in Nov-Dec holiday season)
yearly = 60 * np.sin(2*np.pi*(t - 305)/365.25)
yearly = np.where(np.sin(2*np.pi*(t-305)/365.25) > 0, yearly*1.8, yearly*0.6)

# promotion flag: random promo campaigns, ~5% of days, boosts demand
promo = np.zeros(n_days)
promo_days = np.random.choice(n_days, size=int(n_days*0.06), replace=False)
promo[promo_days] = 1
promo_effect = promo * np.random.normal(70, 15, n_days)

# holiday flag (fixed-date public holidays relevant to Kenya + global retail)
holiday_dates = []
for y in [2023, 2024, 2025]:
    holiday_dates += [f"{y}-01-01", f"{y}-05-01", f"{y}-06-01", f"{y}-10-20",
                       f"{y}-12-12", f"{y}-12-25", f"{y}-12-26", f"{y}-11-24"]
holiday_dates = pd.to_datetime(holiday_dates)
is_holiday = dates.isin(holiday_dates).astype(int)
holiday_effect = is_holiday * np.random.normal(90, 20, n_days)

noise = np.random.normal(0, 18, n_days)

demand = trend + weekly + yearly + promo_effect + holiday_effect + noise
demand = np.clip(demand, 20, None).round().astype(int)

df = pd.DataFrame({
    "date": dates,
    "units_sold": demand,
    "on_promotion": promo.astype(int),
    "is_public_holiday": is_holiday,
})

df.to_csv("/home/claude/week8/data/historical_demand.csv", index=False)
print(df.head(10))
print(df.tail(5))
print(df.shape)
print(df["units_sold"].describe())
