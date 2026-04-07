import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
import matplotlib.pyplot as plt

# 1. Өгөгдөл ачааллах (Жишээ нь: 'ub_air_quality.csv')
# Чиний CSV файлд 'temp', 'wind_speed', 'humidity', 'hour' гэсэн баганууд байна гэж үзье.
# Зорилтот багана (Target) нь 'PM2.5' байна.
try:
    df = pd.read_csv('ub_air_quality.csv')
except FileNotFoundError:
    print("CSV файл олдсонгүй. Жишээ дата үүсгэж байна...")
    # Туршилтад зориулсан хиймэл дата үүсгэх
    data = {
        'temp': np.random.uniform(-30, 10, 1000),
        'wind_speed': np.random.uniform(0, 15, 1000),
        'humidity': np.random.uniform(20, 90, 1000),
        'hour': np.random.randint(0, 24, 1000),
        'PM2.5': np.random.uniform(10, 500, 1000)
    }
    df = pd.DataFrame(data)

# 2. Өгөгдөл бэлтгэх (Preprocessing)
X = df[['temp', 'wind_speed', 'humidity', 'hour']] # Оролтын өгөгдөл (Features)
y = df['PM2.5'] # Таамаглах утга (Target)

# Өгөгдлөө сургах (Train) болон шалгах (Test) гэж хоёр хуваана
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Модель сонгох ба сургах (Random Forest)
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 4. Таамаглал дэвшүүлэх
predictions = model.predict(X_test)

# 5. Үр дүнг шалгах
mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print(f"Mean Absolute Error: {mae:.2f}")
print(f"R2 Score (Нарийвчлал): {r2:.2f}")

# 6. Үр дүнг график дээр харуулах
plt.figure(figsize=(10, 6))
plt.scatter(y_test, predictions, alpha=0.5)
plt.xlabel("Бодит PM2.5")
plt.ylabel("Таамагласан PM2.5")
plt.title("Бодит болон Таамагласан утгуудын харьцуулалт")
plt.show()