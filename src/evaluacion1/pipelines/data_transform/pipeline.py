"""
Pipeline de transformación de datos.
"""

from kedro.pipeline import Pipeline, node, pipeline

from .nodes import (
    merge_empleados_evaluaciones,
    merge_empleados_ausencias,
    merge_empleados_capacitaciones,
    crear_dataset_maestro,
    transformar_dataset_maestro,
)


def create_pipeline(**kwargs) -> Pipeline:
    """
    Crea el pipeline de transformación de datos.

    Realiza merges, features derivadas, pivot, groupby, normalización y codificación.
    """
    return pipeline(
        [
            node(
                func=merge_empleados_evaluaciones,
                inputs=["int_empleados", "int_evaluaciones"],
                outputs="prm_empleados_evaluaciones",
                name="merge_empleados_evaluaciones",
            ),
            node(
                func=merge_empleados_ausencias,
                inputs=["int_empleados", "int_ausencias"],
                outputs="prm_empleados_ausencias",
                name="merge_empleados_ausencias",
            ),
            node(
                func=merge_empleados_capacitaciones,
                inputs=["int_empleados", "int_capacitaciones"],
                outputs="prm_empleados_capacitaciones",
                name="merge_empleados_capacitaciones",
            ),
            node(
                func=crear_dataset_maestro,
                inputs=[
                    "prm_empleados_evaluaciones",
                    "prm_empleados_ausencias",
                    "prm_empleados_capacitaciones",
                ],
                outputs="prm_dataset_maestro_raw",
                name="crear_dataset_maestro",
            ),
            node(
                func=transformar_dataset_maestro,
                inputs="prm_dataset_maestro_raw",
                outputs="prm_dataset_maestro",
                name="transformar_dataset_maestro",
            ),
        ]
    )