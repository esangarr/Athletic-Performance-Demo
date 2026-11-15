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
        
def filter(num, min, max):
    """Si se sale de rango lo mete al rango ya sea como valor máximo o minimo"""
    try:
        num = int(num)
        if num < min:
            num = min
        if num > max:
            num = max   
        return num
    except ValueError:
        print(f"Valor inválido. Se tomara como valor nulo).")
        return None

def dataInput():
    """Pide los datos al usuario."""
    print("\n--- Ingreso de datos diarios ---")
    print_options()
    sleep = filter((input("Ingresa tu nivel del sueño (1-10): ")), 1,10)
    hunger = filter((input("Ingresa tu nivel del apetito (1-10): ")), 1,10)
    mood = filter((input("Ingresa tu nivel del ánimo (1-10): ")), 1,10)
    load = filter((input("Ingresa tu percepción de la carga (1-10): ")), 1,10)
    return sleep, hunger, mood, load

def registrar_dia():
    """Junta la fecha con los datos y los guarda en el JSON."""
    calendario_datos = cargar_datos()

    fecha_input = input("\nIngresa la fecha (AAAA-MM-DD) o presiona Enter para hoy: ")

    if fecha_input:
        try:
            datetime.datetime.strptime(fecha_input, "%Y-%m-%d")
        except ValueError:
            print("Formato de fecha incorrecto. Se usará la fecha de hoy.")
            fecha_input = datetime.date.today().strftime("%Y-%m-%d")

    print(f"\n¡Guardando datos para el {fecha_input}!")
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

def generar_grafica_semanal_pandas( fecha_consulta_str):
    # 1. Hacemos una copia y aseguramos que 'Fecha' sea tipo datetime
    df_semana = get_dataFrame().copy()
    df_semana['Fecha'] = pd.to_datetime(df_semana['Fecha'])
    
    # 2. Calculamos inicio (Lunes) y fin (Domingo) de la semana usando Pandas Timedelta
    fecha_consulta_obj = pd.to_datetime(fecha_consulta_str)
    dias_para_lunes = fecha_consulta_obj.weekday()
    
    fecha_inicio_semana = fecha_consulta_obj - pd.Timedelta(days=dias_para_lunes)
    fecha_fin_semana = fecha_inicio_semana + pd.Timedelta(days=6)
    
    # 3. Filtramos el DataFrame directamente con una condición (máscara)
    mascara = (df_semana['Fecha'] >= fecha_inicio_semana) & (df_semana['Fecha'] <= fecha_fin_semana)
    df_semana = df_semana[mascara].sort_values(by='Fecha')
    
    if df_semana.empty:
        print("No hay datos para esta semana.")
        return

    # 4. Sumamos todas las columnas en una sola línea
    columnas_metricas = ['Sueño', 'Apetito', 'Ánimo', 'Carga Muscular']
    df_semana['Total_Diario'] = df_semana[columnas_metricas].mean(axis=1, skipna=True) * 4
    
    # 5. Generamos las etiquetas (L, M, M, J, V, S, D) para el eje X
    dias_espanol = ["L", "M", "M", "J", "V", "S", "D"]
    etiquetas_dias = [dias_espanol[fecha.weekday()] for fecha in df_semana['Fecha']]
    
    # 6. Graficamos
    plt.figure(figsize=(12, 5))
    posiciones_x = range(len(df_semana))
    
    plt.plot(posiciones_x, df_semana['Total_Diario'], marker='o', linestyle='-', color='black', linewidth=1.5)
    plt.xticks(posiciones_x, etiquetas_dias)

    titulo_inicio = fecha_inicio_semana.strftime("%Y-%m-%d")
    titulo_fin = fecha_fin_semana.strftime("%Y-%m-%d")
    
    plt.title(f'Valoración Semanal {titulo_inicio} a {titulo_fin}', fontsize=14, fontweight='bold')
    plt.xlabel('Días', fontsize=12)
    plt.ylabel('Puntuación Total', fontsize=12)
    
    plt.grid(True, linestyle='--', alpha=0.7) 
    plt.ylim(0, 40)
    plt.axhline(y=20, color='red', linestyle='--', alpha=0.3)
    
    plt.tight_layout()
    plt.show()

def generar_grafica_mensual_pandas( month, year):
    """Genera una gráfica con todos los días registrados en un mes y año específicos usando Pandas."""
    # 1. Hacemos una copia y aseguramos el formato datetime
    df_mes = get_dataFrame().copy()
    df_mes['Fecha'] = pd.to_datetime(df_mes['Fecha'])
    
    # 2. Filtramos usando los atributos .dt.month y .dt.year de Pandas
    mascara = (df_mes['Fecha'].dt.month == month) & (df_mes['Fecha'].dt.year == year)
    df_mes = df_mes[mascara].sort_values(by='Fecha')
    
    # Si el DataFrame filtrado está vacío, avisamos y salimos
    if df_mes.empty:
        print(f"No hay registros para el mes {month} del año {year}.")
        return

    # 3. Sumamos todas las columnas de forma directa (vectorizada)
    columnas_metricas = ['Sueño', 'Apetito', 'Ánimo', 'Carga Muscular']
    df_mes['Total_Diario'] = df_mes[columnas_metricas].mean(axis=1, skipna=True) * 4
    
    # 4. Extraemos el número de día de las fechas para las etiquetas del eje X
    # .dt.day saca el número (1 al 31) y .astype(str) lo convierte a texto
    etiquetas_dias = df_mes['Fecha'].dt.day.astype(str).tolist()

    # 5. Configuramos la gráfica
    plt.figure(figsize=(12, 5))
    posiciones_x = range(len(df_mes))
    
    plt.plot(posiciones_x, df_mes['Total_Diario'], marker='o', linestyle='-', color='black', linewidth=1.5)
    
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

    print(df_mes)  
    
def generar_grafica_anual_pandas(year):
    df_anual = get_dataFrame().copy()
    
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

def generar_excel_datos():

    print("1. Generar Excel de un mes")
    print("2. Generar Excel de un año")

    opcion = input("Selecciona una opción (1-2): ")

    match opcion:
        case "1":
            df_mes = get_dataFrame().copy()
            df_mes['Fecha'] = pd.to_datetime(df_mes['Fecha'])
            month = int(input("Ingrese el mes (1-12): "))
            year = int(input("Ingrese el año: "))
            mascara = (df_mes['Fecha'].dt.month == month) & (df_mes['Fecha'].dt.year == year)
            df_mes = df_mes[mascara].sort_values(by='Fecha')

            df_mes.to_csv(f'Datos del mes {month:02d}/{year}.csv', index=False)

        case "2":
            df_anual = get_dataFrame().copy()
            df_anual['Fecha'] = pd.to_datetime(df_anual['Fecha'])
            year = int(input("Ingrese el año: "))
            mascara = (df_anual['Fecha'].dt.year == year)
            df_anual = df_anual[mascara].sort_values(by='Fecha')

            df_anual.to_csv(f'Datos del año {year}.csv', index=False)

        case _:
            print("Opción no válida. Saliendo del programa.")

def borrar_datos():
    """Borra todos los datos del archivo JSON."""
    confirmacion = input("¿Estás seguro de que deseas borrar todos los datos? (s/n): ")
    if confirmacion.lower() == 's':
        guardar_datos({})
        print("Todos los datos han sido borrados.")
    else:
        print("Operación cancelada.")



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

    while True:
        print("\n--- Menú Principal ---")
        print("1. Registrar datos del día")
        print("2. Generar gráfica semanal")
        print("3. Generar gráfica mensual")
        print("4. Generar gráfica anual")
        print("5. Generar Excel de datos")
        print("6. Borrar todos los datos")
        print("7. Salir")
        print("\n--- Menú Principal ---")

        opcion = input("Selecciona una opción (1-7): ")

        match opcion:
            case "1":
                registrar_dia()
            case "2":
                fecha_consulta = input("Ingresa una fecha de la semana (AAAA-MM-DD): ")
                generar_grafica_semanal_pandas(fecha_consulta)
            case "3":
                mes = int(input("Ingresa el mes (1-12): "))
                year = int(input("Ingresa el año (AAAA): "))
                generar_grafica_mensual_pandas(mes, year)
            case "4":
                year = int(input("Ingresa el año (AAAA): "))
                df = get_dataFrame()
                generar_grafica_anual_pandas(year)
            case "5":  
                generar_excel_datos()
            case "6":
                borrar_datos()
            case "7":
                print("Saliendo del programa...")
                break
            case _:
                print("Opción no válida. Intenta nuevamente.")


if __name__ == "__main__":
    main()