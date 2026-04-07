"""
This is a boilerplate pipeline 'data_ingestion'
generated using Kedro 1.3.1
"""

from kedro.pipeline import Pipeline, node, pipeline

from .nodes import generar_diagnostico_inicial


def create_pipeline(**kwargs) -> Pipeline:
    """
    Crea el pipeline de ingesta de datos.

    Conecta los datasets crudos con el nodo que genera el
    reporte de diagnóstico inicial.
    """
    return pipeline(
        [
            node(
                func=generar_diagnostico_inicial,
                inputs=[
                    "raw_empleados",
                    "raw_ausencias",
                    "raw_capacitaciones",
                    "raw_evaluaciones",
                ],
                outputs="rep_reporte_calidad",
                name="nodo_generar_diagnostico_inicial",
                tags=["ingestion", "reporting"],
            )
        ]
    )
