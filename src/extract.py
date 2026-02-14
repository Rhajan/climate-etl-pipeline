"""
Módulo de Extração - Consome dados da API Open-Meteo
"""
import requests
from typing import List, Dict
import json


class OpenMeteoExtractor:
    """Extrai dados climáticos da API Open-Meteo."""
    
    BASE_URL = "https://api.open-meteo.com/v1/forecast"
    
    # Cidades brasileiras com suas coordenadas (latitude, longitude)
    CITIES = {
        "São Paulo": {"latitude": -23.5505, "longitude": -46.6333},
        "Rio de Janeiro": {"latitude": -22.9068, "longitude": -43.1729},
        "Belo Horizonte": {"latitude": -19.9167, "longitude": -43.9345},
        "Salvador": {"latitude": -12.9789, "longitude": -38.5069},
        "Brasília": {"latitude": -15.7942, "longitude": -47.8822},
    }
    
    def __init__(self):
        """Inicializa o extrator."""
        self.session = requests.Session()
    
    def extract_city_data(self, city_name: str, lat: float, lon: float) -> Dict:
        """
        Extrai dados horários de uma cidade específica.
        
        Args:
            city_name: Nome da cidade
            lat: Latitude
            lon: Longitude
            
        Returns:
            Dicionário com os dados da API
        """
        params = {
            "latitude": lat,
            "longitude": lon,
            "hourly": "temperature_2m,relative_humidity_2m",
            "timezone": "America/Sao_Paulo",
            "forecast_days": 1  # Último dia disponível
        }
        
        try:
            response = self.session.get(self.BASE_URL, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            data["city"] = city_name
            data["latitude"] = lat
            data["longitude"] = lon
            
            return data
            
        except requests.exceptions.RequestException as e:
            print(f"Erro ao extrair dados de {city_name}: {e}")
            return None
    
    def extract_all_cities(self) -> List[Dict]:
        """
        Extrai dados de todas as cidades cadastradas.
        
        Returns:
            Lista com dados de todas as cidades
        """
        all_data = []
        
        print("Iniciando extração de dados das cidades...")
        for city_name, coords in self.CITIES.items():
            print(f"Extraindo dados de {city_name}...")
            city_data = self.extract_city_data(
                city_name,
                coords["latitude"],
                coords["longitude"]
            )
            
            if city_data:
                all_data.append(city_data)
        
        print(f"Extração concluída! {len(all_data)} cidades processadas.")
        return all_data
