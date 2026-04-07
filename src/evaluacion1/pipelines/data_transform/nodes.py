"""
Nodos para el pipeline de transformación de datos.
"""

import pandas as pd
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split
import numpy as np


def merge_empleados_evaluaciones(df_empleados: pd.DataFrame, df_evaluaciones: pd.DataFrame) -> pd.DataFrame:
    """
    Merge empleados con evaluaciones por id_empleado.
    """
    return pd.merge(df_empleados, df_evaluaciones, on='id_empleado', how='left')


def merge_empleados_ausencias(df_empleados: pd.DataFrame, df_ausencias: pd.DataFrame) -> pd.DataFrame:
    """
    Merge empleados con ausencias por id_empleado.
    """
    return pd.merge(df_empleados, df_ausencias, on='id_empleado', how='left')


def merge_empleados_capacitaciones(df_empleados: pd.DataFrame, df_capacitaciones: pd.DataFrame) -> pd.DataFrame:
    """
    Merge empleados con capacitaciones por id_empleado.
    """
    return pd.merge(df_empleados, df_capacitaciones, on='id_empleado', how='left')


def crear_dataset_maestro(
    df_emp_eval: pd.DataFrame,
    df_emp_aus: pd.DataFrame,
    df_emp_cap: pd.DataFrame
) -> pd.DataFrame:
    """
    Crear dataset maestro uniendo todos los merges.
    Usar outer join para incluir todos.
    """
    # Primero, merge emp_eval con emp_aus
    maestro = pd.merge(df_emp_eval, df_emp_aus, on='id_empleado', how='outer', suffixes=('_eval', '_aus'))
    # Luego con emp_cap
    maestro = pd.merge(maestro, df_emp_cap, on='id_empleado', how='outer', suffixes=('', '_cap'))
    return maestro


def transformar_dataset_maestro(df: pd.DataFrame) -> pd.DataFrame:
    """
    Aplicar transformaciones avanzadas: features derivadas, pivot, groupby, normalización, codificación.
    Optimizado con vectorización.
    """
    df = df.copy()

    # Features derivadas con vectorización
    # Calcular antigüedad en años
    df['antiguedad'] = (pd.Timestamp.now() - df['fecha_ingreso']).dt.days / 365.25

    # Total ausencias por empleado (groupby vectorizado)
    if 'dias' in df.columns:
        df['total_ausencias'] = df.groupby('id_empleado')['dias'].transform('sum').fillna(0)

    # Promedio evaluaciones (asumiendo columna 'puntuacion' o similar; ajustar)
    # Asumir hay 'evaluacion' en evaluaciones
    eval_cols = [col for col in df.columns if 'evaluacion' in col.lower() or 'puntuacion' in col.lower()]
    if eval_cols:
        df['promedio_evaluacion'] = df.groupby('id_empleado')[eval_cols[0]].transform('mean').fillna(0)

    # Pivot table: contar ausencias por tipo
    if 'tipo_ausencia' in df.columns:
        pivot_ausencias = df.pivot_table(
            index='id_empleado',
            columns='tipo_ausencia',
            values='dias',
            aggfunc='sum',
            fill_value=0
        ).add_prefix('ausencias_')
        df = df.merge(pivot_ausencias, on='id_empleado', how='left')

    # Groupby: métricas por departamento
    dept_metrics = df.groupby('departamento').agg({
        'salario': 'mean',
        'antiguedad': 'mean',
        'total_ausencias': 'mean'
    }).rename(columns=lambda x: f'dept_{x}').reset_index()
    df = df.merge(dept_metrics, on='departamento', how='left')

    # Normalizar columnas numéricas con StandardScaler (vectorizado)
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    scaler = StandardScaler()
    df[numeric_cols] = scaler.fit_transform(df[numeric_cols])

    # Codificar categóricas con LabelEncoder (para ordinales) o OneHot
    cat_cols = df.select_dtypes(include=['object']).columns
    for col in cat_cols:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col].astype(str))

    # Para optimización memoria, usar chunking si grande, pero aquí pequeño
    return df