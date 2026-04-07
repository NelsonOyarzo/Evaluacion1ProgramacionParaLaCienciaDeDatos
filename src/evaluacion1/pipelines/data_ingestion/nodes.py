"""
This is a boilerplate pipeline 'data_ingestion'
generated using Kedro 1.3.1
"""

import pandas as pd


def generar_diagnostico_inicial(
    df_empleados: pd.DataFrame,
    df_ausencias: pd.DataFrame,
    df_capacitaciones: pd.DataFrame,
    df_evaluaciones: pd.DataFrame,
) -> pd.DataFrame:
    """
    Genera un reporte de diagnóstico inicial de calidad de datos para los datasets crudos.

    Esta función lee los datos de entrada en su estado crudo y consolida 
    métricas de volumen (filas, columnas) e indicadores de calidad básicos
    (valores nulos totales, porcentaje de completitud y filas duplicadas).
    
    El reporte es útil como validación de integridad (sanity check) 
    inmediatamente después de la ingesta de los CSVs.

    Args:
        df_empleados: DataFrame de pandas con los datos crudos de empleados.
        df_ausencias: DataFrame de pandas con los datos crudos de ausencias.
        df_capacitaciones: DataFrame de pandas con los datos de capacitaciones.
        df_evaluaciones: DataFrame de pandas con los datos de evaluaciones de desempeño.

    Returns:
        pd.DataFrame: Un DataFrame resumen con las columnas:
            - 'Dataset': Nombre del conjunto de datos.
            - 'Filas': Número total de registros.
            - 'Columnas': Número total de columnas.
            - 'Valores_Nulos': Total de casillas (celdas) nulas.
            - 'Porcentaje_Nulos': Proporción total de nulos en porcentaje.
            - 'Filas_Duplicadas': Cantidad de registros duplicados idénticos.
    """
    # Mapear los DataFrames a sus nombres de dominio
    datasets = {
        "Empleados": df_empleados,
        "Ausencias": df_ausencias,
        "Capacitaciones": df_capacitaciones,
        "Evaluaciones": df_evaluaciones,
    }

    reporte_metricas = []

    # Iterar sobre cada dataset para calcular las métricas
    for nombre, df in datasets.items():
        n_filas = len(df)
        n_columnas = len(df.columns)
        n_nulos = df.isnull().sum().sum()
        
        # Calcular porcentaje de nulos evitando divisiones por cero
        if n_filas > 0 and n_columnas > 0:
            pct_nulos = (n_nulos / (n_filas * n_columnas)) * 100
        else:
            pct_nulos = 0.0
            
        n_duplicados = df.duplicated().sum()

        reporte_metricas.append(
            {
                "Dataset": nombre,
                "Filas": n_filas,
                "Columnas": n_columnas,
                "Valores_Nulos": n_nulos,
                "Porcentaje_Nulos": round(pct_nulos, 2),
                "Filas_Duplicadas": n_duplicados,
            }
        )

    # Convertir la lista de diccionarios en DataFrame
    df_reporte = pd.DataFrame(reporte_metricas)

    return df_reporte
