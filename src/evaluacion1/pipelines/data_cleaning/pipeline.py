"""
Pipeline de limpieza de datos.
"""

from kedro.pipeline import Pipeline, node, pipeline

from .nodes import (
    limpiar_empleados,
    limpiar_ausencias,
    limpiar_capacitaciones,
    limpiar_evaluaciones,
)


def create_pipeline(**kwargs) -> Pipeline:
    """
    Crea el pipeline de limpieza de datos.

    Limpia cada dataset individualmente y guarda en intermediate.
    """
    return pipeline(
        [
            node(
                func=limpiar_empleados,
                inputs="raw_empleados",
                outputs="int_empleados",
                name="limpiar_empleados",
            ),
            node(
                func=limpiar_ausencias,
                inputs="raw_ausencias",
                outputs="int_ausencias",
                name="limpiar_ausencias",
            ),
            node(
                func=limpiar_capacitaciones,
                inputs="raw_capacitaciones",
                outputs="int_capacitaciones",
                name="limpiar_capacitaciones",
            ),
            node(
                func=limpiar_evaluaciones,
                inputs="raw_evaluaciones",
                outputs="int_evaluaciones",
                name="limpiar_evaluaciones",
            ),
        ]
    )