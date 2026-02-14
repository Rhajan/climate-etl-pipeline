"""
Módulo de Transformação - Normaliza e cura os dados climáticos
"""
import pandas as pd
from typing import List, Dict
from datetime import datetime


class ClimateTransformer:
    """Transforma e normaliza dados climáticos brutos."""
    
    def __init__(self):
        """Inicializa o transformador."""
        self.df = None
    
    def transform_data(self, raw_data: List[Dict]) -> pd.DataFrame:
        """
        Transforma dados brutos em um DataFrame normalizado.
        
        Args:
            raw_data: Lista de dicionários com dados brutos da API
            
        Returns:
            DataFrame normalizado com colunas padronizadas
        """
        print("Iniciando transformação dos dados...")
        
        normalized_records = []
        
        for city_data in raw_data:
            city_name = city_data.get("city")
            latitude = city_data.get("latitude")
            longitude = city_data.get("longitude")
            
            hourly_data = city_data.get("hourly", {})
            timestamps = hourly_data.get("time", [])
            temperatures = hourly_data.get("temperature_2m", [])
            humidity = hourly_data.get("relative_humidity_2m", [])
            
            # Criar registro para cada hora
            for timestamp, temp, humid in zip(timestamps, temperatures, humidity):
                record = {
                    "city": city_name,
                    "latitude": latitude,
                    "longitude": longitude,
                    "temperature": temp,
                    "humidity": humid,
                    "datetime_coleta": pd.to_datetime(timestamp)
                }
                normalized_records.append(record)
        
        # Criar DataFrame
        self.df = pd.DataFrame(normalized_records)
        
        # Normalizar tipos de dados
        self.df = self._normalize_dtypes()
        
        print(f"Transformação concluída! Total de registros: {len(self.df)}")
        return self.df
    
    def _normalize_dtypes(self) -> pd.DataFrame:
        """
        Normaliza os tipos de dados do DataFrame.
        
        Returns:
            DataFrame com tipos de dados normalizados
        """
        df = self.df.copy()
        
        # Garantir tipos de dados
        df["city"] = df["city"].astype("string")
        df["latitude"] = df["latitude"].astype("float64")
        df["longitude"] = df["longitude"].astype("float64")
        df["temperature"] = df["temperature"].astype("float64")
        df["humidity"] = df["humidity"].astype("float64")
        df["datetime_coleta"] = pd.to_datetime(df["datetime_coleta"])
        
        # Ordenar por cidade e data
        df = df.sort_values(by=["city", "datetime_coleta"]).reset_index(drop=True)
        
        return df
    
    def get_dataframe(self) -> pd.DataFrame:
        """
        Retorna o DataFrame transformado.
        
        Returns:
            DataFrame normalizado
        """
        if self.df is None:
            raise ValueError("Nenhum dado foi transformado ainda. Execute transform_data() primeiro.")
        
        return self.df
    
    def show_sample(self, n: int = 5) -> None:
        """
        Exibe uma amostra dos dados transformados.
        
        Args:
            n: Número de linhas a exibir
        """
        if self.df is not None:
            print(f"\nAmostra dos dados (primeiras {n} linhas):")
            print(self.df.head(n).to_string())
            print(f"\nInformações do DataFrame:")
            print(self.df.info())
