import pandas as pd

# ==========================================
# 1. CONFIGURACIÓN DE RUTAS
# ==========================================
datos = r"C:\Users\zabu\Desktop\pilaresd\atemurci.xlsx"
limpios_excel = r"C:\Users\zabu\Desktop\pilaresd\atemurci_limpio_5_hojas.xlsx"


# ==========================================
# 2. FUNCIÓN ÚNICA DE LIMPIEZA (REUTILIZABLE)
# ==========================================
def limpiar_hoja(df):
    """
    Esta función procesa y limpia un DataFrame individual (una hoja).
    Mapea las actividades y el sexo de forma automática.
    """
    # Asegurar que los nombres de las columnas estén en mayúsculas y sin espacios
    df.columns = df.columns.astype(str).str.strip().str.upper()

    # 1. Parseo de fechas seguro
    if 'FECHA' in df.columns:
        # Primero convertimos a fecha manejando errores (vuelve NaT los textos como 'LUNES')
        df['FECHA'] = pd.to_datetime(df['FECHA'], dayfirst=True, errors='coerce')
        
        # Eliminamos filas que no tengan una fecha válida antes de quitar la zona horaria
        df = df.dropna(subset=['FECHA'])
        
        # SOLUCIÓN AL ERROR: Quitamos cualquier rastro de zona horaria para que Excel lo soporte
        df['FECHA'] = df['FECHA'].dt.tz_localize(None)

    # 2. Limpieza de filas de asueto o registros vacíos (Filtro de densidad)
    # Exigimos que al menos 5 columnas tengan datos reales para conservar la fila
    df = df.dropna(thresh=5).copy()

    # 3. Validación y unificación del texto (ACTIVIDAD)
    def mantener_taller_limpio(valor):
        if pd.isna(valor): 
            return 'unknown'
        
        # Quitamos espacios en blanco al inicio y al final
        valor = str(valor).strip()

        if valor in ['VIERNES DIVERTIDO', 'VIERNES  DIVERTIDO', 'V. DIVERTIDO']: 
            return 'viernes_divertido'
        elif valor in ['COMPUTACIÓN BÁSICA', 'COMPUTACIÓN  BÁSICA']:
            return 'computacion_basica'
        elif valor in ['ECOEMS']:
            return 'ecoems'
        elif valor in ['ASESORIAS', 'ASESORIA']:
            return 'asesoria'
        elif valor in ['ASESORIA BACHILLERATO']:
            return 'asesoria_bachillerato'
        elif valor in ['REGISTRO DE PREPA EN LINEA SEP', 'REGISTRO PREPA  EN LINEA SEP']:
            return 'registro_prepa_en_linea_sep'
        elif valor in ['SECU', 'SECUNDARIA', 'SECU.']:
            return 'secundaria'
        elif valor in ['Ingreso a Bachillerato', 'ASESORIA INGRESO A ECOMES']:
            return 'ingreso_ecoems'
        elif valor in ['REGISTRO DE EXAMEN UNICO', 'REGISTRO EXAMEN ÚNICO']:
            return 'registro_examen_unico'
        elif valor in ['PREPA ABIERTA']:
            return 'prepa_abierta'
        elif valor in ['Nuevo Folio PILARES']:
            return 'nuevo_folio_pilares'
        elif valor in ['PRIMARIA']:
            return 'primaria'
        elif valor in ['Registro -Prepa en Línea SEP']:
            return 'registro_prepa_linea_sep'
        elif valor in ['Prepa en Línea SEP', 'PREP. LINEA SEP', 'PREPA EN LINEA SEP', 'Prepa en Línea SEP ']:
            return 'prepa_linea_sep'
        elif valor in ['PILARES Modular']:
            return 'pilares_modular'
        elif valor in ["ASESORIA DE RC"]:
            return 'asesoria_rc'
        elif valor in ['CANVA']:
            return 'canva'
        elif valor in ['CREAR TU PROPIA PELICULA']:
            return 'crea_tu_propia_pelicula'
        elif valor in ['CURSO DE VERANO']:
            return 'curso_verano'
        elif valor in ['DÍA DE LAS MADRES']:
            return 'dia_de_las_madres'
        elif valor in ['Español']:
            return 'español'
        elif valor in ['Examen Único']:
            return 'examen_unico'
        elif valor in ['HISTORIAS PARA ARMAR']:
            return 'historias_para_armar'
        elif valor in ['INEA ALFA']:
            return 'inea_alfa'
        elif valor in ['INEA PRIMARIA']:
            return 'inea_primaria'
        elif valor in ['Inglés']:
            return 'ingles'
        elif valor in ['Lecto -escritura', 'Lecto - textura', 'Lecto-escritura']:
            return 'lecto_escritura'
        elif valor in ['Lect -Kinder', 'Lecto - Kinder', 'LECTO - KINDER']:
            return 'lecto_kinder'
        elif valor in ['MATE EX. UNICO']:
            return 'examen_unico_mate'
        elif valor in ['Regularización PRIMARIA']:
            return 'regularizacion_primaria'
        elif valor in ['Regularización SECUNDARIA']:
            return 'regularizacion_secundaria'
        elif valor in ['TAC']:
            return 'tac'
        elif valor in ['USO DE CELULAR']:
            return 'uso_celular'
        elif valor in ['2 SEC MATE']:
            return 'mate_2do_secu'
        elif valor in ['ACTIVIDAD']:
            return 'actividad'
        elif valor in ['ASESORIAS']:
            return 'asesorias'
        elif valor in ['ASESORIAS MATE']:
            return 'asesoria_mate'
        elif valor in ['BIOLOGÍA EX. UNICO']:
            return 'biologia_examen_unico'
        elif valor in ['DIBUJO ARQUITECTONICO']:
            return 'diibujo_arquitectonico'
        elif valor in ['HISTORIAS PARA ARMAR', 'H.PARA ARMAR']:
            return 'historias_para_armar'
        elif valor in ['INEA SECUNDARIA']:
            return 'inea_secundaria'
        elif valor in ['INGRESO A LICENCIATURA']:
            return 'ingreso_licenciatura'
        elif valor in ['MATE COMIPEMS']:
            return 'mate_comipems'
        elif valor in ['MATE EX. UNICO']:
            return 'mate_examen_unico'
        elif valor in ['MATE INGRESO A BACHILLERATO']:
            return 'mate_ingreso_bachillerato'
        elif valor in ['MATE MODULAR']:
            return 'mate_modular'
        elif valor in ['PENSAMIENTO INGRESO A BACHILLERATO']:
            return 'pensamiento_mate_ingreso_bachillerato'
        elif valor in ['RAZONAMIENTO MATEMATICO COMIPEMS']:
            return 'razonamiento_mate_comipems'
        elif valor in ['TALLER LUDICO']:
            return 'taller_ludico'
        elif valor in ['DEEPSEEK', 'deepseek']:
            return 'deepseek'
        elif valor in ['BACHI PILARES']:
            return 'bachillerato_pilares'
        elif valor in ['FOLIO']:
            return 'folio'
        elif valor in ['INEA']:
            return 'inea'
        elif valor in ['TALLERES']:
            return 'talleres'
        elif valor in ['USO DE CELULAR']:
            return 'uso_de_celular'
        elif valor in ['TRAMITES EN LÍNEA', 'TRAMITE EN L.']:
            return 'tramites_linea'
        elif valor in ['INFORMES']:
            return 'informes'
        elif valor in ['TALERES NIÑOS']:
            return 'talleres_niños'
        elif valor in ['E. UNICO PILARES', 'EXAMEN U.P']:
            return 'examen_unico_pilares'
        elif valor in ['CONVERSATORIO']:
            return 'conversatorio'
        elif valor in ['REGISTRO DE BECA PILARES ']:
            return 'registro_beca_pilares'
        else: 
            return 'desconocido'
    
    if 'ACTIVIDAD' in df.columns:
        df['actividad_limpia'] = df['ACTIVIDAD'].apply(mantener_taller_limpio)

    # 4. Validación del campo SEXO
    def parsear_sexo(valor):
        if pd.isna(valor): 
            return 'unknown'
        valor = str(valor).strip().upper()
        if valor in ['MASCULINO', 'HOMBRE', 'H']: 
            return 'masculino'
        elif valor in ['MUJER', 'FEMENINO', 'M', 'F']: 
            return 'femenino'
        else: 
            return 'desconocido'

    if 'SEXO' in df.columns:
        df['sexo_limpio'] = df['SEXO'].apply(parsear_sexo)
        
    return df


# ==========================================
# 3. FUNCIÓN COORDINADORA DEL PIPELINE (ETL)
# ==========================================
def proceso_etl_completo():
    """
    Lee las hojas del Excel, las limpia, les asigna su respectivo profesor,
    y construye la Tabla de Hechos (Fact_Asistencia) con nombres de columna exactos.
    """
    try:
        with pd.ExcelWriter(limpios_excel, engine='openpyxl') as writer:
            
            nombres_nuevas_hojas = [
                'MIRIAM_Limpio', 
                'WENDI_Limpio', 
                'ERNESTO_Limpio', 
                'HELEN_Limpio',
                'YUSINNI_Limpio'
            ]
            
            # Lista donde guardaremos los datos limpios para unificarlos al final
            registros_para_hechos = []
            
            # 1. PROCESAMIENTO INDIVIDUAL
            for indice in range(len(nombres_nuevas_hojas)):
                nombre_destino = nombres_nuevas_hojas[indice]
                print(f"Procesando hoja original (Índice {indice})...")
                
                # Lectura de la hoja
                df_original = pd.read_excel(datos, sheet_name=indice, header=1)
                
                # Ejecución de la limpieza (aquí se añaden 'actividad_limpia' y 'sexo_limpio')
                df_procesado = limpiar_hoja(df_original)
                
                # Guardamos la hoja limpia individual por si se requiere revisar por separado
                df_procesado.to_excel(writer, sheet_name=nombre_destino, index=False)
                
                # Clonamos para construir la tabla de hechos asignando el Profesor de Origen
            
                df_para_fact = df_procesado.copy()
                df_para_fact['PROFESOR_ORIGEN'] = nombre_destino.replace('_Limpio', '')
                
                registros_para_hechos.append(df_para_fact)
                print(f" -> Hoja '{nombre_destino}' procesada exitosamente. Registros: {len(df_procesado)}")
                
            # ===================================================
            # 2. CONSTRUCCIÓN EXACTA DE LA TABLA DE HECHOS
            # ===================================================
            print("\nGenerando Tabla de Hechos unificada (Fact_Asistencia)...")
            
            # Unimos verticalmente todos los renglones
            fact_asistencia = pd.concat(registros_para_hechos, ignore_index=True)
            
            # RECORTE CONTROLADO: Usamos exactamente las minúsculas y mayúsculas que Pandas asignó
            columnas_necesarias = [
                'FECHA', 
                'FOLIO PILARES', 
                'actividad_limpia', 
                'sexo_limpio', 
                'PROFESOR_ORIGEN'
            ]
            
            # Validamos que existan en el set de datos final y filtramos de golpe
            columnas_existentes = [col for col in columnas_necesarias if col in fact_asistencia.columns]
            fact_asistencia = fact_asistencia[columnas_existentes].copy()
            
            # Inyección de la métrica numérica base
            fact_asistencia['CANTIDAD_ASISTENCIA'] = 1
            
            # Guardamos la Tabla de Hechos como la pestaña principal del nuevo archivo
            fact_asistencia.to_excel(writer, sheet_name='Fact_Asistencia', index=False)
            
        print(f"\n--- ¡ETL GLOBAL FINALIZADO CON ÉXITO! ---")
        print(f"Registros totales en 'Fact_Asistencia': {len(fact_asistencia)}")
        print(f"Archivo guardado correctamente en: {limpios_excel}")

    except Exception as e:
        print(f"Hubo un error general en la ejecución del pipeline: {e}")


# ==========================================
# 4. DISPARADOR DEL SCRIPT
# ==========================================
if __name__ == '__main__':
    proceso_etl_completo()