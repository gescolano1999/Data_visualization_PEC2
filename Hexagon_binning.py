import pandas as pd
import altair as alt
import os


csv_file_path = r"C:\Users\PC\Downloads\AQI and Lat Long of Countries.csv"

output_directory = r"C:\Users\PC\Apps\Data_visualization"

output_file = "AQI_global_hexagon_binning.html"

output_html_path = os.path.join(output_directory, output_file)

try:
    df = pd.read_csv(csv_file_path)
    df = df.dropna(subset=['lat', 'lng'])
except FileNotFoundError:
    print(f"ERROR: No se encontró el archivo de datos en la ruta:")
    print(f"{csv_file_path}")
    print("Por favor, verifica que el archivo exista en esa ubicación.")
    exit()
except Exception as e:
    print(f"Error al leer el archivo: {e}")
    exit()

print(f"Cargados {len(df)} puntos. Generando visualización HTML...")


chart = alt.Chart(df).mark_rect().encode(
    x=alt.X('lng', bin=alt.Bin(maxbins=100), title='Longitud (lng)'),
    
    y=alt.Y('lat', bin=alt.Bin(maxbins=100), title='Latitud (lat)'),
    
    color=alt.Color(
        'count()', 
        scale=alt.Scale(type='log', range='heatmap'), 
        legend=alt.Legend(title='Log(Número de Ciudades)')
    ),
    
    # Tooltips para ver el conteo al pasar el ratón
    tooltip=['count()']

).properties(
    title='Densidad Global de Puntos de Monitoreo de Calidad del Aire',
    width=800,
    height=500
).interactive() 

try:
    chart.save(output_html_path)
    print(f"\n¡Éxito! Visualización HTML guardada como:")
    print(f"{output_html_path}")
except Exception as e:
    print(f"\nError al guardar el archivo HTML:")
    print(e)
    print("Recuerda que necesitas las bibliotecas 'altair' y 'pandas'.")
    print("Instálalas en tu terminal VSC con: py -m pip install altair pandas")