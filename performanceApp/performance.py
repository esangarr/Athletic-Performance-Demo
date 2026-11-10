import json
import datetime
import matplotlib.pyplot as plt
import pandas as pd
import random

dias_espanol = ["L", "M", "M", "J", "V", "S", "D"]

sleepInter = {10: "Noche en vela", 
              9: "Apenas dormí", 
              8: "Muy inquieto", 
              7: "Inquieto", 
              6: "Desperte a veces", 
              5: "Superficial", 
              4: "Regular", 
              3: "Bueno", 
              2: "Profundo", 
              1: "Muy profundo"}

hungerInter = {10: "Totalmente inapetente", 
               9: "Bastante inapetente", 
               8: "Inapetente", 
               7: "Comí forzado", 
               6: "Regular", 
               5: "Algo de Apetito", 
               4: "Bastante Apetito", 
               3: "Demasiado apetito", 
               2: "Mucho apetito", 
               1: "Muchisimo apetito"}

moodInter = {10: "Desganado", 
             9: "Desmotivado", 
             8: "Muy apático", 
             7: "Apático", 
             6: "Algo apático", 
             5: "Normal", 
             4: "Motivado", 
             3: "Muy motivado", 
             2: "Demasiado motivado", 
             1: "Eufórico"}

loadInter = {10: "Extrema", 
             9: "Fuertísima", 
             8: "Muy fuerte", 
             7: "Fuerte", 
             6: "Algo fuerte", 
             5: "Moderada", 
             4: "Ligera", 
             3: "Muy debíl", 
             2: "Demasiado débil", 
             1: "Inpercettible"}

ARCHIVO_JSON = "registro_calendario.json"

def cargar_datos():
    """Lee el archivo JSON. Si no existe, devuelve un diccionario vacío."""
    try:
        # Usamos encoding='utf-8' para que guarde bien los acentos
        with open(ARCHIVO_JSON, "r", encoding='utf-8') as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return {} # Retorna un diccionario vacío si el archivo no existe aún

def guardar_datos(datos):
    """Guarda el diccionario de Python en el archivo JSON."""
    with open(ARCHIVO_JSON, "w", encoding='utf-8') as archivo:
        # indent=4 lo formatea bonito con espacios, ensure_ascii=False respeta los acentos
        json.dump(datos, archivo, indent=4, ensure_ascii=False)

def print_options():
        print(f"""
            -------- Sueño --------     -------- Apetito --------     -------- Ánimo --------     ---- Carga Muscular ---- 
            Noche en vela       - 1     Totalmente inapetente - 1     Desganado           - 1     Extrema              - 1
            Apenas dormí        - 2     Bastante inapetente   - 2     Desmotivado         - 2     Fuertísima           - 2
            Muy inquieto        - 3     Inapetente            - 3     Muy apático         - 3     Muy fuerte           - 3
            Inquieto            - 4     Comí forzado          - 4     Apático             - 4     Fuerte               - 4
            Desperte a veces    - 5     Regular               - 5     Algo apático        - 5     Algo fuerte          - 5
            Superficial         - 6     Algo de Apetito       - 6     Normal              - 6     Moderada             - 6
            Regular             - 7     Bastante Apetito      - 7     Motivado            - 7     Ligera               - 7
            Bueno               - 8     Demasiado apetito     - 8     Muy motivado        - 8     Muy debíl            - 8
            Profundo            - 9     Mucho apetito         - 9     Demasiado motivado  - 9     Demasiado débil      - 9
            Muy profundo        - 10    Muchisimo apetito     - 10    Eufórico            - 10    Inpercettible        - 10
            """)
        
def out_range(num, min, max):
    """Si se sale de rango lo mete al rango ya sea como valor máximo o minimo"""
    if num < min:
        num = min
    if num > max:
        num = max
    return num

def dataInput():
    """Pide los datos al usuario."""
    print("\n--- Ingreso de datos diarios ---")
    print_options()
    sleep = int(input("Ingresa tu nivel del sueño (1-10): "))
    hunger = int(input("Ingresa tu apetito (1-10): "))
    mood = int(input("Ingresa tu estado de animo (1-10): "))
    load = int(input("Ingresa tu percepcion de la carga (1-10): "))
    return out_range(sleep,1,10), out_range(hunger,1,10), out_range(mood,1,10), out_range(load,1,10)

def registrar_dia():
    """Junta la fecha con los datos y los guarda en el JSON."""
    calendario_datos = cargar_datos()
    
    fecha_input = input("\nIngresa la fecha (AAAA-MM-DD) o presiona Enter para hoy: ")
    if not fecha_input:
        fecha_input = datetime.date.today().strftime("%Y-%m-%d")
        
    s, h, m, l = dataInput()
    
    # 4. Guardamos el número (para tus futuras gráficas) y el texto (para que sea entendible)
    calendario_datos[fecha_input] = {
        "sueno": {
            "valor_numerico": s,
            "descripcion": sleepInter.get(s, "Valor fuera de rango. Se tomo el valor mínimmo o máximo del rango")
        },
        "apetito": {
            "valor_numerico": h,
            "descripcion": hungerInter.get(h, "Valor fuera de rango. Se tomo el valor mínimmo o máximo del rango")
        },
        "animo": {
            "valor_numerico": m,
            "descripcion": moodInter.get(m, "Valor fuera de rango. Se tomo el valor mínimmo o máximo del rango")
        },
        "carga": {
            "valor_numerico": l,
            "descripcion": loadInter.get(l, "Valor fuera de rango. Se tomo el valor mínimmo o máximo del rango")
        }
    }
    
    # 5. Guardamos en el archivo de texto JSON
    guardar_datos(calendario_datos)
    print(f"\n¡Datos del {fecha_input} guardados exitosamente!")


    datos = cargar_datos()
    
    if not datos:
        return # Si no hay datos, no hacemos nada

    fechas = []
    sumas_totales = []

    # 1. Ordenamos las fechas cronológicamente
    fechas_ordenadas = sorted(datos.keys())

    # 2. Sumamos los valores de cada día
    for fecha in fechas_ordenadas:
        dia_data = datos[fecha]
        
        # Obtenemos los valores numéricos y los sumamos
        # Usamos .get("valor_numerico", 0) por si algún dato llega a faltar, asuma 0
        suma_dia = (
            dia_data.get("sueno", {}).get("valor_numerico", 0) +
            dia_data.get("apetito", {}).get("valor_numerico", 0) +
            dia_data.get("animo", {}).get("valor_numerico", 0) +
            dia_data.get("carga", {}).get("valor_numerico", 0)
        )
        
        # Guardamos la fecha para el eje X y la suma para el eje Y
        fechas.append(fecha)
        sumas_totales.append(suma_dia)

    # 3. Configuramos la gráfica (estilo similar al de tu imagen)
    plt.figure(figsize=(10, 5)) # Tamaño de la ventana
    
    # Dibujamos la línea con marcadores en cada punto
    # marker='o' pone los puntitos, linestyle='-' hace la línea continua
    plt.plot(fechas, sumas_totales, marker='o', linestyle='-', color='black', linewidth=1.5)

    # 4. Personalizamos los ejes y títulos
    plt.title('Rendimiento', fontsize=14, fontweight='bold')
    plt.xlabel('Días', fontsize=12)
    plt.ylabel('Valoración', fontsize=12)
    
    # Giramos las fechas del eje X para que no se amontonen si son muchos días
    plt.xticks(rotation=45)
    
    # Agregamos una cuadrícula de fondo igual a la de la imagen 1000031583.jpg
    plt.grid(True, linestyle='--', alpha=0.7) 
    
    # Ajustamos los márgenes para que no se corte nada
    plt.tight_layout()

    # 5. ¡Mostramos la gráfica en pantalla!
    plt.show()

def generar_grafica_semanal(week):

    try:
        with open(ARCHIVO_JSON, "r", encoding='utf-8') as archivo:
            datos = json.load(archivo)
    except FileNotFoundError:
        print("No hay datos para graficar.")
        return

    etiquetas_dias = []
    fechas_semana = []
    sumas_totales = []

    fecha_consulta_str = week # Es jueves
    fecha_consulta_obj = datetime.datetime.strptime(fecha_consulta_str, "%Y-%m-%d")

    dias_para_lunes = fecha_consulta_obj.weekday()
    fecha_inicio_semana = fecha_consulta_obj - datetime.timedelta(days=dias_para_lunes)

    fecha_fin_semana = fecha_inicio_semana + datetime.timedelta(days=6)

   
    for fecha in datos.keys():
        fecha_obj = datetime.datetime.strptime(fecha, "%Y-%m-%d")
    
        # Comprobamos si la fecha del JSON está entre el lunes y el domingo calculados
        if fecha_inicio_semana <= fecha_obj <= fecha_fin_semana:
            fechas_semana.append(fecha)

    fechas_ordenadas = sorted(fechas_semana)
    print(fechas_ordenadas)

    for fecha in fechas_ordenadas:
        dia_data = datos[fecha]
        
        fecha_obj = datetime.datetime.strptime(fecha, "%Y-%m-%d")
        inicial_dia = dias_espanol[fecha_obj.weekday()]
        
        suma_dia = (
            dia_data.get("sueno", {}).get("valor_numerico", 0) +
            dia_data.get("apetito", {}).get("valor_numerico", 0) +
            dia_data.get("animo", {}).get("valor_numerico", 0) +
            dia_data.get("carga", {}).get("valor_numerico", 0)
        )
        
        etiquetas_dias.append(inicial_dia)
        sumas_totales.append(suma_dia)

    plt.figure(figsize=(12, 5))
    
    posiciones_x = range(len(etiquetas_dias))
    
    # 2. Graficamos usando los números en el eje X para que la línea siempre avance
    plt.plot(posiciones_x, sumas_totales, marker='o', linestyle='-', color='black', linewidth=1.5)

    plt.xticks(posiciones_x, etiquetas_dias)

    plt.title(f'Valoración Semanal  {fecha_inicio_semana.strftime("%Y-%m-%d")} a {fecha_fin_semana.strftime("%Y-%m-%d")}', fontsize=14, fontweight='bold')
    plt.xlabel('Días', fontsize=12)
    plt.ylabel('Puntuación Total', fontsize=12)
    
    plt.grid(True, linestyle='--', alpha=0.7) 
    plt.tight_layout()
    plt.ylim(0, 40)
    plt.axhline(y=40/2, color='red', linestyle='--', alpha=0.3)
    plt.show()

    print(type(datos))

def generar_grafica_mensual(month, year):
    """Genera una gráfica con todos los días registrados en un mes y año específicos."""
    try:
        with open(ARCHIVO_JSON, "r", encoding='utf-8') as archivo:
            datos = json.load(archivo)
    except FileNotFoundError:
        print("No hay datos para graficar.")
        return

    etiquetas_dias = []
    sumas_totales = []
    fechas_del_mes = []

    for fecha in datos.keys():
        fecha_obj = datetime.datetime.strptime(fecha, "%Y-%m-%d")
        if fecha_obj.month == month and fecha_obj.year == year:
            fechas_del_mes.append(fecha)

    fechas_ordenadas = sorted(fechas_del_mes)

    if not fechas_ordenadas:
        print(f"No hay registros para el mes {month} del año {year}.")
        return

    for fecha in fechas_ordenadas:
        dia_data = datos[fecha]
        fecha_obj = datetime.datetime.strptime(fecha, "%Y-%m-%d")
        
        etiqueta = str(fecha_obj.day) 
        
        suma_dia = (
            dia_data.get("sueno", {}).get("valor_numerico", 0) +
            dia_data.get("apetito", {}).get("valor_numerico", 0) +
            dia_data.get("animo", {}).get("valor_numerico", 0) +
            dia_data.get("carga", {}).get("valor_numerico", 0)
        )
        
        etiquetas_dias.append(etiqueta)
        sumas_totales.append(suma_dia)

    # 4. Configuramos la gráfica
    plt.figure(figsize=(12, 5))
    posiciones_x = range(len(etiquetas_dias))
    
    plt.plot(posiciones_x, sumas_totales, marker='o', linestyle='-', color='black', linewidth=1.5)
    
    # Colocamos los números de los días en el eje X
    plt.xticks(posiciones_x, etiquetas_dias)

    # Título dinámico que muestra el mes y año consultado
    plt.title(f'Valoración Mensual ({month:02d}/{year})', fontsize=14, fontweight='bold')
    plt.xlabel('Día del mes', fontsize=12)
    plt.ylabel('Puntuación Total', fontsize=12)
    
    plt.ylim(0, 40) 
    plt.axhline(y=20, color='red', linestyle='--', alpha=0.4, label='Límite')
    
    plt.grid(True, linestyle='--', alpha=0.7) 
    plt.tight_layout()
    plt.show()

def get_dataFrame():
    """Devuelve un DataFrame de pandas con los datos del JSON."""
    datos = cargar_datos()
    
    if not datos:
        return pd.DataFrame() 

    fechas = []
    sueno = []
    apetito = []
    animo = []
    carga = []

    for fecha, dia_data in sorted(datos.items()):
        fechas.append(fecha)
        sueno.append(dia_data.get("sueno", {}).get("valor_numerico", 0))
        apetito.append(dia_data.get("apetito", {}).get("valor_numerico", 0))
        animo.append(dia_data.get("animo", {}).get("valor_numerico", 0))
        carga.append(dia_data.get("carga", {}).get("valor_numerico", 0))

    df = pd.DataFrame({
        "Fecha": fechas,
        "Sueño": sueno,
        "Apetito": apetito,
        "Ánimo": animo,
        "Carga Muscular": carga
    })

    df['Fecha'] = pd.to_datetime(df['Fecha'])
    df.index = [dias_espanol[fecha.weekday()] for fecha in df['Fecha']]

    print(df)

    return df

def generar_grafica_anual_pandas(df, year):
    df_anual = df.copy()
    
    df_anual['Fecha'] = pd.to_datetime(df_anual['Fecha'])
    
    df_anual = df_anual[df_anual['Fecha'].dt.year == year]
    
    if df_anual.empty:
        print(f"No hay registros para el año {year}.")
        return

    df_anual['Total_Diario'] = df_anual['Sueño'] + df_anual['Apetito'] + df_anual['Ánimo'] + df_anual['Carga Muscular']
    
    # 4. Agrupamos por mes y calculamos el promedio
    # dt.month extrae el número del mes (1 a 12)
    promedios_mensuales = df_anual.groupby(df_anual['Fecha'].dt.month)['Total_Diario'].mean()
    
    # 5. Preparamos los datos para graficar
    # Pandas agrupa solo los meses que existen. Para que la gráfica siempre muestre los 12 meses,
    # hacemos un 'reindex' del 1 al 12 y rellenamos con 0 los meses sin datos.
    promedios_mensuales = promedios_mensuales.reindex(range(1, 13), fill_value=None)
    
    meses_nombres = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
    
    # 6. Creamos la gráfica
    plt.figure(figsize=(10, 5))
    posiciones_x = range(12)
    
    # Extraemos los valores de nuestra serie de Pandas (.values)
    plt.plot(posiciones_x, promedios_mensuales.values, marker='s', linestyle='-', color='blue', linewidth=2)
    
    plt.xticks(posiciones_x, meses_nombres)

    plt.title(f'Rendimiento Promedio Anual ({year})', fontsize=14, fontweight='bold')
    plt.xlabel('Meses', fontsize=12)
    plt.ylabel('Promedio de Fatiga', fontsize=12)
    
    plt.ylim(4, 40)
    plt.axhline(y=(40+4)/2, color='red', linestyle='--', alpha=0.4, label='Límite')
    
    plt.grid(True, linestyle='--', alpha=0.7) 
    plt.tight_layout()
    plt.show()
    return df_anual

def sim_reg_mes(dias):
    """Simula el registro de un mes completo con datos aleatorios."""
    calendario_datos = cargar_datos()
    
    # Obtenemos la fecha actual
    fecha_actual = datetime.date.today()
    
    # Iteramos sobre los últimos 30 días
    for i in range(dias):
        fecha = fecha_actual - datetime.timedelta(days=i)
        fecha_str = fecha.strftime("%Y-%m-%d")
        
        # Generamos valores aleatorios entre 1 y 10 para cada categoría
        s = random.randint(1, 10)
        h = random.randint(1, 10)
        m = random.randint(1, 10)
        l = random.randint(1, 10)
        
        calendario_datos[fecha_str] = {
            "sueno": {
                "valor_numerico": s,
                "descripcion": sleepInter.get(s, "Valor fuera de rango. Se tomo el valor mínimmo o máximo del rango")
            },
            "apetito": {
                "valor_numerico": h,
                "descripcion": hungerInter.get(h, "Valor fuera de rango. Se tomo el valor mínimmo o máximo del rango")
            },
            "animo": {
                "valor_numerico": m,
                "descripcion": moodInter.get(m, "Valor fuera de rango. Se tomo el valor mínimmo o máximo del rango")
            },
            "carga": {
                "valor_numerico": l,
                "descripcion": loadInter.get(l, "Valor fuera de rango. Se tomo el valor mínimmo o máximo del rango")
            }
        }
    
    guardar_datos(calendario_datos)
    print("Simulación de un mes completa y guardada exitosamente.")



def main(args=None):
    ##sim_reg_mes(365)
    get_dataFrame()
    generar_grafica_semanal("2026-11-08")
    generar_grafica_mensual(10, 2026)
    generar_grafica_anual_pandas(get_dataFrame(), 2026)

    ##registrar_dia()
    ##print_options()

if __name__ == "__main__":
    main()