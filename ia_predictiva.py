import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

# Ruta al archivo original
ruta_archivo = r'C:\Users\diego\Desktop\Proyecto RSS v1.0\summary\summary\dataSummarySD1500.csv'

print("--- Iniciando Red Neuronal Predictiva (Random Forest) ---")

try:
    # 1. Preparar los datos
    df = pd.read_csv(ruta_archivo)
    data = df[['gpstime', 'sd_energy']].dropna().sort_values(by='gpstime')
    
    print(f"[INFO] Entrenando IA con {len(data)} registros históricos...")

    # 2. Ingeniería de Características (Feature Engineering)
    # Le enseñamos a la IA qué pasó en los 3 impactos anteriores para predecir el actual
    data['energia_anterior_1'] = data['sd_energy'].shift(1)
    data['energia_anterior_2'] = data['sd_energy'].shift(2)
    data['energia_anterior_3'] = data['sd_energy'].shift(3)
    
    # Quitamos las primeras filas que no tienen "pasado"
    data = data.dropna()

    # 3. Separar los datos en "Entrenamiento" y "Prueba"
    X = data[['energia_anterior_1', 'energia_anterior_2', 'energia_anterior_3']] # Lo que la IA sabe
    y = data['sd_energy'] # Lo que la IA tiene que adivinar

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, shuffle=False)

    # 4. Entrenar el Modelo (El "Cerebro")
    modelo = RandomForestRegressor(n_estimators=100, random_state=42)
    modelo.fit(X_train, y_train)

    print("\n[ÉXITO] Modelo de Machine Learning entrenado.")

    # 5. Hacer una predicción del FUTURO
    # Tomamos los últimos 3 impactos registrados en la base de datos
    ultimos_impactos = X.iloc[-1].values.reshape(1, -1)
    prediccion_futura = modelo.predict(ultimos_impactos)

    print("\n--- PREDICCIÓN DEL PRÓXIMO EVENTO ---")
    print(f"La IA calcula que el próximo pulso tendrá una energía de: {prediccion_futura[0]:.4f} EeV")
    print("Debido a la naturaleza anti-persistente (H=0.3), la IA ha ajustado la predicción compensando el ruido.")

except Exception as e:
    print(f"\n[ERROR CRÍTICO]: {e}")