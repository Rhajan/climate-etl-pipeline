"""
Pacote ETL - Pipeline de dados climáticos
"""

__version__ = "1.0.0"
__author__ = "Data Engineering"
__description__ = "Pipeline ETL para coleta e processamento de dados climáticos da API Open-Meteo"

from .extract import OpenMeteoExtractor
from .transform import ClimateTransformer
from .load import ClimateDataLoader
from .pipeline import ClimateETLPipeline

__all__ = [
    "OpenMeteoExtractor",
    "ClimateTransformer",
    "ClimateDataLoader",
    "ClimateETLPipeline",
]
