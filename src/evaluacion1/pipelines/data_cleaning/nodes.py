"""
Nodos para el pipeline de limpieza de datos.
"""

import pandas as pd
from scipy import stats
import numpy as np


def limpiar_empleados(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpia el dataset de empleados aplicando múltiples técnicas.

    - Elimina duplicados
    - Trata valores nulos: imputa salario con mediana, departamento con moda, etc.
    - Corrige tipos de datos
    - Estandariza fechas
    - Normaliza strings
    - Trata outliers en salario usando IQR

    Args:
        df: DataFrame crudo de empleados

    Returns:
        DataFrame limpio
    """
    df = df.copy()

    # Eliminar duplicados
    df = df.drop_duplicates()

    # Corregir tipos
    df['id_empleado'] = pd.to_numeric(df['id_empleado'], errors='coerce').astype('Int64')
    df['salario'] = pd.to_numeric(df['salario'], errors='coerce')

    # Eliminar filas con id_empleado nulo
    df = df.dropna(subset=['id_empleado'])

    # Normalizar strings
    string_cols = ['nombre', 'rut', 'departamento', 'cargo', 'tipo_contrato', 'jornada']
    for col in string_cols:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip().str.title()

    # Estandarizar fechas
    df['fecha_ingreso'] = pd.to_datetime(df['fecha_ingreso'], errors='coerce', dayfirst=True)

    # Tratar nulos
    # Salario: mediana
    if 'salario' in df.columns:
        df['salario'] = df['salario'].fillna(df['salario'].median())

    # Departamento: moda
    if 'departamento' in df.columns:
        mode_dept = df['departamento'].mode()
        if not mode_dept.empty:
            df['departamento'] = df['departamento'].fillna(mode_dept[0])

    # Otros strings: dejar como están o imputar 'Desconocido'
    for col in string_cols:
        if col in df.columns:
            df[col] = df[col].fillna('Desconocido')

    # Tratar outliers en salario usando IQR
    if 'salario' in df.columns:
        Q1 = df['salario'].quantile(0.25)
        Q3 = df['salario'].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        df = df[(df['salario'] >= lower_bound) & (df['salario'] <= upper_bound)]

    return df


def limpiar_ausencias(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpia el dataset de ausencias.
    Similar lógica adaptada a las columnas.
    """
    df = df.copy()

    # Eliminar duplicados
    df = df.drop_duplicates()

    # Corregir tipos
    df['id_ausencia'] = pd.to_numeric(df['id_ausencia'], errors='coerce').astype('Int64')
    df['id_empleado'] = pd.to_numeric(df['id_empleado'], errors='coerce').astype('Int64')
    df['dias'] = pd.to_numeric(df['dias'], errors='coerce')

    # Eliminar filas con id_ausencia nulo
    df = df.dropna(subset=['id_ausencia'])

    # Normalizar strings
    string_cols = ['tipo_ausencia', 'justificada']
    for col in string_cols:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip().str.title()

    # Estandarizar fechas
    df['fecha_inicio'] = pd.to_datetime(df['fecha_inicio'], errors='coerce')
    df['fecha_fin'] = pd.to_datetime(df['fecha_fin'], errors='coerce')

    # Tratar nulos
    # id_empleado: si nulo, quizás drop o imputar, pero asumimos drop
    df = df.dropna(subset=['id_empleado'])

    # dias: mediana
    if 'dias' in df.columns:
        df['dias'] = df['dias'].fillna(df['dias'].median())

    # tipo_ausencia: moda
    if 'tipo_ausencia' in df.columns:
        mode_tipo = df['tipo_ausencia'].mode()
        if not mode_tipo.empty:
            df['tipo_ausencia'] = df['tipo_ausencia'].fillna(mode_tipo[0])

    # justificada: moda
    if 'justificada' in df.columns:
        mode_just = df['justificada'].mode()
        if not mode_just.empty:
            df['justificada'] = df['justificada'].fillna(mode_just[0])

    # Tratar outliers en dias usando IQR
    if 'dias' in df.columns:
        Q1 = df['dias'].quantile(0.25)
        Q3 = df['dias'].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        df = df[(df['dias'] >= lower_bound) & (df['dias'] <= upper_bound)]

    return df


def limpiar_capacitaciones(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpia el dataset de capacitaciones.
    Adaptar según columnas; asumir similares.
    """
    # Asumir columnas similares: id_capacitacion, id_empleado, fecha, etc.
    # Para simplicidad, lógica genérica
    df = df.copy()

    df = df.drop_duplicates()

    # Corregir tipos numéricos
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    # Strings
    string_cols = df.select_dtypes(include=['object']).columns
    for col in string_cols:
        df[col] = df[col].astype(str).str.strip().str.title()

    # Fechas: buscar columnas con 'fecha'
    date_cols = [col for col in df.columns if 'fecha' in col.lower()]
    for col in date_cols:
        df[col] = pd.to_datetime(df[col], errors='coerce')

    # Imputar nulos: numéricos mediana, strings moda
    for col in numeric_cols:
        df[col] = df[col].fillna(df[col].median())

    for col in string_cols:
        mode_val = df[col].mode()
        if not mode_val.empty:
            df[col] = df[col].fillna(mode_val[0])

    # Outliers en numéricos usando IQR
    for col in numeric_cols:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        df = df[(df[col] >= lower_bound) & (df[col] <= upper_bound)]

    return df


def limpiar_evaluaciones(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpia el dataset de evaluaciones.
    Similar a capacitaciones.
    """
    # Lógica similar
    df = df.copy()

    df = df.drop_duplicates()

    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    string_cols = df.select_dtypes(include=['object']).columns
    for col in string_cols:
        df[col] = df[col].astype(str).str.strip().str.title()

    date_cols = [col for col in df.columns if 'fecha' in col.lower()]
    for col in date_cols:
        df[col] = pd.to_datetime(df[col], errors='coerce')

    for col in numeric_cols:
        df[col] = df[col].fillna(df[col].median())

    for col in string_cols:
        mode_val = df[col].mode()
        if not mode_val.empty:
            df[col] = df[col].fillna(mode_val[0])

    for col in numeric_cols:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        df = df[(df[col] >= lower_bound) & (df[col] <= upper_bound)]

    return df