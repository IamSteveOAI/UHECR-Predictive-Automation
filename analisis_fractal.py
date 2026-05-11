import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

try:
    from hurst import compute_Hc
except ImportError:
    print("\n[ERROR DE SISTEMA] Falta la librería matemática.")
    print("Por favor, ejecuta en la terminal: pip install hurst")
    exit()

# Volvemos a conectar a la antena principal (el archivo completo original)
ruta_archivo = r'C:\Users\diego\Desktop\Proyecto RSS v1.0\summary\summary\dataSummarySD1500.csv'

print("--- Iniciando Escaneo Fractal (Exponente de Hurst) ---")

try:
    # 1. Cargar el dataset completo
    df = pd.read_csv(ruta_archivo)
    
    # Buscamos las columnas exactas
    columnas_reales = ['gpstime', 'sd_energy']
    data = df[columnas_reales].dropna().copy()
    
    # Ordenamos cronológicamente para que la secuencia tenga sentido
    data = data.sort_values(by='gpstime')
    
    # Extraemos la secuencia pura de energía como un array de NumPy
    serie_energia = data['sd_energy'].values

    print(f"\n[PROCESANDO] Analizando {len(serie_energia)} impactos cósmicos en busca de memoria fractal...")

    # 2. El Cerebro Matemático: Cálculo del Exponente de Hurst
    # kind='random_walk' asume que estamos analizando una serie de eventos acumulativos
    H, c, datos_fractales = compute_Hc(serie_energia, kind='random_walk', simplified=True)

    # 3. Diagnóstico de la IA
    print("\n--- DIAGNÓSTICO FRACTAL ---")
    print(f"Exponente de Hurst (H) = {H:.4f}")

    if np.isclose(H, 0.5, atol=0.05):
        print("RESULTADO: H ~ 0.5. Ruido Blanco. El cosmos es puramente aleatorio.")
    elif H > 0.55:
        print("RESULTADO: H > 0.5. [¡ANOMALÍA!] Serie Persistente. Hay un patrón fractal oculto. Posible transmisión de los Resonantes.")
    elif H < 0.45:
        print("RESULTADO: H < 0.5. Serie Anti-persistente. Comportamiento inusualmente correctivo.")

    # 4. Visualización de la Estructura Fractal 
    plt.figure(figsize=(10, 6))
    plt.plot(datos_fractales[0], c*datos_fractales[0]**H, color="cyan", label=f"Tendencia Fractal (H={H:.2f})")
    plt.scatter(datos_fractales[0], datos_fractales[1], color="magenta", s=15, alpha=0.6, label="Dispersión de Energía")
    plt.xscale('log')
    plt.yscale('log')
    plt.xlabel('Intervalo de Tiempo (Log)')
    plt.ylabel('Rango Rescalado (Log)')
    plt.title('Análisis R/S: Buscando la Firma de los Resonantes')
    plt.legend()
    plt.grid(True, linestyle=':', alpha=0.5)
    
    print("\n[PROCESO] Generando proyección visual...")
    plt.show()

except Exception as e:
    print(f"\n[ERROR CRÍTICO]: {e}")