import time
import pandas as pd
import numpy as np
import warnings
from datetime import datetime

# Evitamos que salgan advertencias rojas en la consola para mantenerla limpia
warnings.filterwarnings('ignore')

try:
    from hurst import compute_Hc
    from sklearn.ensemble import RandomForestRegressor
except ImportError:
    print("[ERROR] Faltan librerías. Ejecuta: pip install hurst scikit-learn pandas numpy")
    exit()

# Configuración del Sistema
RUTA_ARCHIVO = r'C:\Users\diego\Desktop\Proyecto RSS v1.0\summary\summary\dataSummarySD750.csv'
TIEMPO_ESPERA_SEGUNDOS = 10  # Cada cuánto tiempo el sistema busca "nuevos" datos

def pipeline_automatizado():
    """Esta función es el núcleo de tu IA. Ejecuta todo el proceso de golpe."""
    hora_actual = datetime.now().strftime("%H:%M:%S")
    print(f"\n[{hora_actual}] --- INICIANDO CICLO DE ESCANEO AUTOMATIZADO ---")

    try:
        # 1. INGESTA Y LIMPIEZA
        df = pd.read_csv(RUTA_ARCHIVO)
        data = df[['gpstime', 'sd_energy']].dropna().sort_values(by='gpstime')
        total_eventos = len(data)
        
        # 2. ANÁLISIS FRACTAL (Extracción de Características)
        serie_energia = data['sd_energy'].values
        H, _, _ = compute_Hc(serie_energia, kind='random_walk', simplified=True)
        
        print(f"[*] Datos procesados: {total_eventos} impactos.")
        print(f"[*] Exponente de Hurst calculado: H = {H:.4f}")
        
        if H > 0.55:
            estado_fractal = "ALERTA: Patrón Persistente (Rítmico) Detectado."
        elif H < 0.45:
            estado_fractal = "ANOMALÍA: Reversión a la media detectada (Feedback loop)."
        else:
            estado_fractal = "ESTADO NORMAL: Ruido blanco cósmico."
        print(f"[*] Diagnóstico: {estado_fractal}")

        # 3. PREDICCIÓN DE INTELIGENCIA ARTIFICIAL
        # Preparamos los datos con la historia de los 3 eventos previos
        data['lag_1'] = data['sd_energy'].shift(1)
        data['lag_2'] = data['sd_energy'].shift(2)
        data['lag_3'] = data['sd_energy'].shift(3)
        data_modelo = data.dropna()

        X = data_modelo[['lag_1', 'lag_2', 'lag_3']]
        y = data_modelo['sd_energy']

        # Entrenamos el motor de predicción
        modelo = RandomForestRegressor(n_estimators=50, random_state=42)
        modelo.fit(X, y)

        # Predecimos el futuro
        ultimos_datos = X.iloc[-1].values.reshape(1, -1)
        prediccion = modelo.predict(ultimos_datos)[0]

        print("-" * 50)
        print(f"[PREDICCIÓN IA] Energía esperada para el próximo impacto: {prediccion:.4f} EeV")
        print("-" * 50)

    except FileNotFoundError:
        print(f"[ERROR CRÍTICO] No se encontró el archivo de datos en: {RUTA_ARCHIVO}")
    except Exception as e:
        print(f"[ERROR DE SISTEMA] Fallo en el pipeline: {e}")

# ==========================================
# BUCLE DE EJECUCIÓN CONTINUA (EL DAEMON)
# ==========================================
if __name__ == "__main__":
    print("=" * 60)
    print("SISTEMA DE MONITOREO RSS - ESTADO: EN LÍNEA")
    print("Presiona Ctrl+C en la terminal para apagar el sistema.")
    print("=" * 60)
    
    try:
        while True:
            # Ejecuta todo el proceso
            pipeline_automatizado()
            
            # Pone a dormir el script antes del siguiente ciclo
            print(f"\n[ORQUESTADOR] Escaneo completado. Entrando en reposo por {TIEMPO_ESPERA_SEGUNDOS} segundos...")
            time.sleep(TIEMPO_ESPERA_SEGUNDOS)
            
    except KeyboardInterrupt:
        # Se ejecuta cuando presionas Ctrl + C para detenerlo de forma segura
        print("\n\n[APAGADO] Secuencia de apagado iniciada por el usuario. Sistema fuera de línea.")