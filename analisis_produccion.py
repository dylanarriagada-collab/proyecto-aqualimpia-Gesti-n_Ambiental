# Importación de librerías 
# Archivo: analisis_produccion.py 
# Este script está diseñado para ser reutilizable en distintos análisis 
# relacionados con niveles de producción e indicadores AquaLimpia S.A.
import numpy as np 
import pandas as pd
from joblib import dump 

def calcular_indicadores(produccion): 
    """ 
    Calcula indicadores de producción (caudal promedio y desviación estándar)
    a partir de valores diarios. 
    """ 
    promedio = np.mean(produccion) 
    desviacion = np.std(produccion, ddof=1) 
    return { 
        "produccion_promedio": promedio, 
        "desviacion_estandar": desviacion 
    }

if __name__ == "__main__": 
    # Cargar el dataset real de la empresa recordando uso de Comas y Puntos-comas
    df = pd.read_csv('AguasRCVS.csv', sep=';', decimal=',')
    
    # Filtrar los datos históricos de una planta específica (ej. Planta Norte)
    datos_planta_norte = df[df['planta'] == 'Planta Norte']
    caudal_historico = datos_planta_norte['caudal_entrada_m3_d'].to_numpy()
    
    # Ejecutar el cálculo con la función modular
    resultados = calcular_indicadores(caudal_historico) 
    
    # Los resultados se guardan para ser reutilizados en otros scripts
    dump(resultados, "indicadores_produccion.joblib")
    print("Indicadores históricos guardados con éxito para Planta Norte.")

    #código1
