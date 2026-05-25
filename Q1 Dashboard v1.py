#Importar Librerías
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Ajustes para que no genere error al uasr ; y no tenga conflictos con las ,
# Se transforma el documento original a CSV ya que hubieron dificultades al usar el original
# generando error. 
df = pd.read_csv('AguasRCVS.csv', sep=';', decimal=',')

# Modificar formato de fecha (Pandas developpers, 2026)
df['fecha_registro'] = pd.to_datetime(df['fecha_registro'])

# Tamaño 14x10 ya que los datos se desordenaban (GeeksforGeeks, 2024)
plt.figure(figsize=(14, 10))

# BARRAS (Consumo de Energía)

plt.subplot(2, 2, 1)
# Energía en energia_aeracion_kWh
resumen_energia = df.groupby('planta')['energia_aeracion_kWh'].sum() #Variables
plt.bar(resumen_energia.index, resumen_energia.values, color='skyblue')
plt.title("Energía en Aeración por Planta") #Etiqueta
plt.xlabel(" ") #Etiqueta
plt.ylabel("(kWh)") #Etiqueta
plt.xticks(rotation=15)

# BARRAS 2

plt.subplot(2, 2, 2)
# Cumplimiento de la noram (1)/ no cumplimiento de la norma (0)
sns.countplot(data=df, x='planta', hue='cumplimiento_norma', palette='Set2') #Variables
plt.title("Cumplimiento de  Norma en cada Planta")#Etiqueta
plt.xlabel(" ")#Etiqueta
plt.ylabel("Registros")#Etiqueta
plt.xticks(rotation=15)
plt.legend(title="Registro de Cumplimiento", labels=['Incumple (0)', 'Cumple (1)'])

# DISPERSIÓN

plt.subplot(2, 2, 3)
# Caudal de entrada y DBO de salida (Relacionado al tratamiento)
sns.scatterplot(data=df, x='caudal_entrada_m3_d', y='DBO_salida_mg_L', hue='planta', alpha=0.8) #Variables
plt.title("Caudal de entrada y DBO de Salida")#Etiqueta
plt.xlabel("Caudal de Entrada (m3/d)")#Etiqueta
plt.ylabel("DBO de Salida (mg/L)")#Etiqueta
plt.grid(True, linestyle='--', alpha=0.5)

# LÍNEAS

plt.subplot(2, 2, 4)
# Orden cronológico [no se representaban correcatmente](Pandas developers, 2026).
df_ordenado = df.sort_values('fecha_registro')#Variables

for planta in df_ordenado['planta'].unique():#Variables
    df_planta = df_ordenado[df_ordenado['planta'] == planta]#Variables
    plt.plot(df_planta['fecha_registro'], df_planta['DBO_salida_mg_L'], marker='.', label=planta, alpha=0.7)#Variables

plt.title("DBO de Salida/Fecha Registro")#Etiqueta
plt.xlabel(" ")#Etiqueta
plt.ylabel("DBO de Salida (mg/L)")#Etiqueta
plt.xticks(rotation=30)#Variables
plt.legend(title="Plantas")#Etiqueta

plt.tight_layout()

plt.show()
