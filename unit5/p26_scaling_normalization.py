import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler

data = pd.DataFrame({
    "age": [22, 25, 31, 38, 45, 52, 29, 41],
    "salary": [25000, 32000, 48000, 61000, 85000, 120000, 40000, 72000],
    "marks": [58, 72, 65, 90, 77, 83, 49, 95],
})

minmax = MinMaxScaler()
standard = StandardScaler()

minmax_scaled = pd.DataFrame(minmax.fit_transform(data), columns=data.columns)
standard_scaled = pd.DataFrame(standard.fit_transform(data), columns=data.columns)

manual_minmax = (data - data.min()) / (data.max() - data.min())
manual_standard = (data - data.mean()) / data.std(ddof=0)

pd.set_option("display.width", 120)
print("Original data")
print(data)
print()
print("Min-Max scaled data, range 0 to 1")
print(minmax_scaled.round(4))
print()
print("Standardised data, mean 0 and standard deviation 1")
print(standard_scaled.round(4))
print()
print("Min-Max check: minimum and maximum of each column")
print(minmax_scaled.agg(["min", "max"]))
print()
print("Standardisation check: mean and standard deviation of each column")
print(pd.DataFrame({"mean": standard_scaled.mean(), "std": standard_scaled.std(ddof=0)}).T.round(4))
print()
print("Manual formula matches scikit-learn (Min-Max):", bool(((manual_minmax - minmax_scaled).abs() < 1e-9).all().all()))
print("Manual formula matches scikit-learn (Standard):", bool(((manual_standard - standard_scaled).abs() < 1e-9).all().all()))
print()
new_student = pd.DataFrame({"age": [35], "salary": [55000], "marks": [80]})
print("New record scaled with the fitted Min-Max scaler")
print(pd.DataFrame(minmax.transform(new_student), columns=data.columns).round(4))
print("New record scaled with the fitted Standard scaler")
print(pd.DataFrame(standard.transform(new_student), columns=data.columns).round(4))
