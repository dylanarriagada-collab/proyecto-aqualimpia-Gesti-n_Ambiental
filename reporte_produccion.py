# Archivo: reporte_produccion.py 
# Este script importa y reutiliza funciones y resultados 
# generados previamente en el análisis de producción. 
import numpy as np 
import pandas as pd
from joblib import load 
# Reutilización de la función definida en el script anterior
from analisis_produccion import calcular_indicadores 

# Cargar el dataset para simular el nuevo período de análisis
df = pd.read_csv('AguasRCVS.csv', sep=';', decimal=',')

# Nuevos datos de producción (usaremos el caudal de la Planta Sur como nuevo período) 
datos_planta_sur = df[df['planta'] == 'Planta Sur']
produccion_nueva = datos_planta_sur['caudal_entrada_m3_d'].to_numpy()

# Reutilización de la función para el período actual
indicadores = calcular_indicadores(produccion_nueva) 

# Carga de resultados históricos guardados del archivo Joblib
indicadores_previos = load("indicadores_produccion.joblib")

# Mostrar los resultados en pantalla
print("Indicadores período actual (Planta Sur):", indicadores) 
print("Indicadores período anterior (Histórico Planta Norte):", indicadores_previos)
#Código2
