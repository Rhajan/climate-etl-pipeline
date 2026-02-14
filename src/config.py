"""
Configurações do Pipeline ETL de Clima
"""

# ============================================================================
# CONFIGURAÇÃO DE CIDADES
# ============================================================================

CITIES = {
    "São Paulo": {
        "latitude": -23.5505,
        "longitude": -46.6333,
        "region": "Southeast"
    },
    "Rio de Janeiro": {
        "latitude": -22.9068,
        "longitude": -43.1729,
        "region": "Southeast"
    },
    "Belo Horizonte": {
        "latitude": -19.9167,
        "longitude": -43.9345,
        "region": "Southeast"
    },
    "Salvador": {
        "latitude": -12.9789,
        "longitude": -38.5069,
        "region": "Northeast"
    },
    "Brasília": {
        "latitude": -15.7942,
        "longitude": -47.8822,
        "region": "Center-West"
    },
}

# ============================================================================
# CONFIGURAÇÃO DA API
# ============================================================================

API_CONFIG = {
    "base_url": "https://api.open-meteo.com/v1/forecast",
    "timeout": 10,
    "hourly_variables": [
        "temperature_2m",
        "relative_humidity_2m"
    ],
    "timezone": "America/Sao_Paulo",
    "forecast_days": 1,  # Último dia disponível
}

# ============================================================================
# CONFIGURAÇÃO DE CAMINHOS
# ============================================================================

PATHS = {
    "base_data": "data",
    "raw": "data/raw",
    "curated": "data/curated",
}

# ============================================================================
# CONFIGURAÇÃO DE ARQUIVOS
# ============================================================================

FILES = {
    "raw_csv": "climate_raw.csv",
    "curated_parquet": "climate_curated.parquet",
}

# ============================================================================
# CONFIGURAÇÃO DE LOGGING
# ============================================================================

LOGGING = {
    "level": "INFO",
    "format": "%(asctime)s - %(levelname)s - %(message)s",
    "date_format": "%Y-%m-%d %H:%M:%S",
}

# ============================================================================
# CONFIGURAÇÃO DE TIPOS DE DADOS
# ============================================================================

DTYPES = {
    "city": "string",
    "latitude": "float64",
    "longitude": "float64",
    "temperature": "float64",
    "humidity": "float64",
    "datetime_coleta": "datetime64[ns]",
}

# ============================================================================
# CONFIGURAÇÃO DO PARQUET
# ============================================================================

PARQUET_CONFIG = {
    "engine": "pyarrow",
    "compression": "snappy",
    "index": False,
}

# ============================================================================
# CONFIGURAÇÃO DE VALIDAÇÃO
# ============================================================================

VALIDATION = {
    "temperature_min": -50.0,  # Mínimo permitido em °C
    "temperature_max": 60.0,   # Máximo permitido em °C
    "humidity_min": 0.0,       # Mínimo permitido em %
    "humidity_max": 100.0,     # Máximo permitido em %
}
