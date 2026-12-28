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

# OUTPUT:
#
# Original data
#    age  salary  marks
# 0   22   25000     58
# 1   25   32000     72
# 2   31   48000     65
# 3   38   61000     90
# 4   45   85000     77
# 5   52  120000     83
# 6   29   40000     49
# 7   41   72000     95
#
# Min-Max scaled data, range 0 to 1
#       age  salary   marks
# 0  0.0000  0.0000  0.1957
# 1  0.1000  0.0737  0.5000
# 2  0.3000  0.2421  0.3478
# 3  0.5333  0.3789  0.8913
# 4  0.7667  0.6316  0.6087
# 5  1.0000  1.0000  0.7391
# 6  0.2333  0.1579  0.0000
# 7  0.6333  0.4947  1.0000
#
# Standardised data, mean 0 and standard deviation 1
#       age  salary   marks
# 0 -1.3778 -1.2026 -1.0559
# 1 -1.0688 -0.9646 -0.1098
# 2 -0.4507 -0.4207 -0.5828
# 3  0.2704  0.0212  1.1066
# 4  0.9915  0.8372  0.2281
# 5  1.7126  2.0270  0.6335
# 6 -0.6567 -0.6927 -1.6641
# 7  0.5795  0.3952  1.4444
#
# Min-Max check: minimum and maximum of each column
#      age  salary  marks
# min  0.0     0.0    0.0
# max  1.0     1.0    1.0
#
# Standardisation check: mean and standard deviation of each column
#       age  salary  marks
# mean  0.0     0.0    0.0
# std   1.0     1.0    1.0
#
# Manual formula matches scikit-learn (Min-Max): True
# Manual formula matches scikit-learn (Standard): True
#
# New record scaled with the fitted Min-Max scaler
#       age  salary   marks
# 0  0.4333  0.3158  0.6739
# New record scaled with the fitted Standard scaler
#       age  salary   marks
# 0 -0.0386 -0.1827  0.4308
