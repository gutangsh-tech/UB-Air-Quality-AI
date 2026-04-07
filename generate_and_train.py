import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

# 1. Realistic Data Generator (Улаанбаатарын уур амьсгалд тохируулсан)
def generate_ub_data(n_samples=2000):
    np.random.seed(42)
    hours = np.random.randint(0, 24, n_samples)
    # Өглөө 8, орой 20 цагт бохирдол их байна гэж загварчлав
    base_pollution = 50 + (np.sin((hours - 8) * np.pi / 12) * 50) + (np.sin((hours - 20) * np.pi / 12) * 50)
    pollution = base_pollution + np.random.normal(0, 15, n_samples)
    
    df = pd.DataFrame({
        'hour': hours,
        'temp': np.random.uniform(-30, 0, n_samples),
        'pm25': np.maximum(10, pollution)
    })
    return df

# 2. Модель сургах
df = generate_ub_data()
X = df[['hour', 'temp']]
y = df['pm25']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestRegressor(n_estimators=100)
model.fit(X_train, y_train)

# 3. Үр дүнг харах
predictions = model.predict(X_test)
print(f"MSE: {mean_squared_error(y_test, predictions):.2f}")

# 4. График
plt.scatter(X_test['hour'], y_test, alpha=0.3, label='Actual')
plt.scatter(X_test['hour'], predictions, alpha=0.3, label='Predicted', color='red')
plt.title('AI Prediction vs Actual Pollution')
plt.legend()
plt.show()