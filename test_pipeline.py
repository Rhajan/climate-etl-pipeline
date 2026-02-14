"""
Testes básicos para o pipeline ETL.
Execute com: python -m pytest test_pipeline.py -v
"""

import pytest
import pandas as pd
from unittest.mock import patch, MagicMock
import sys
from pathlib import Path

# Adicionar src ao path
sys.path.insert(0, str(Path(__file__).parent))

from src.extract import OpenMeteoExtractor
from src.transform import ClimateTransformer
from src.load import ClimateDataLoader


class TestOpenMeteoExtractor:
    """Testes para o módulo de extração."""
    
    def test_cities_defined(self):
        """Testa se as cidades estão definidas."""
        extractor = OpenMeteoExtractor()
        assert len(extractor.CITIES) == 5
        assert "São Paulo" in extractor.CITIES
        assert "Rio de Janeiro" in extractor.CITIES
    
    def test_city_has_coordinates(self):
        """Testa se cada cidade tem coordenadas válidas."""
        extractor = OpenMeteoExtractor()
        for city, coords in extractor.CITIES.items():
            assert "latitude" in coords
            assert "longitude" in coords
            assert isinstance(coords["latitude"], float)
            assert isinstance(coords["longitude"], float)
    
    @patch('src.extract.requests.Session.get')
    def test_extract_city_data_success(self, mock_get):
        """Testa extração bem-sucedida de dados de uma cidade."""
        # Mock da resposta da API
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "hourly": {
                "time": ["2024-01-01T00:00", "2024-01-01T01:00"],
                "temperature_2m": [25.5, 26.0],
                "relative_humidity_2m": [70, 72]
            }
        }
        mock_get.return_value = mock_response
        
        extractor = OpenMeteoExtractor()
        result = extractor.extract_city_data("São Paulo", -23.5505, -46.6333)
        
        assert result is not None
        assert result["city"] == "São Paulo"
        assert result["latitude"] == -23.5505
        assert result["longitude"] == -46.6333


class TestClimateTransformer:
    """Testes para o módulo de transformação."""
    
    @pytest.fixture
    def sample_raw_data(self):
        """Dados brutos de exemplo."""
        return [
            {
                "city": "São Paulo",
                "latitude": -23.5505,
                "longitude": -46.6333,
                "hourly": {
                    "time": ["2024-01-01T00:00", "2024-01-01T01:00"],
                    "temperature_2m": [25.5, 26.0],
                    "relative_humidity_2m": [70, 72]
                }
            }
        ]
    
    def test_transform_data(self, sample_raw_data):
        """Testa transformação de dados brutos."""
        transformer = ClimateTransformer()
        df = transformer.transform_data(sample_raw_data)
        
        assert len(df) == 2
        assert list(df.columns) == [
            "city", "latitude", "longitude", 
            "temperature", "humidity", "datetime_coleta"
        ]
    
    def test_data_types(self, sample_raw_data):
        """Testa se os tipos de dados estão corretos."""
        transformer = ClimateTransformer()
        df = transformer.transform_data(sample_raw_data)
        
        assert df["city"].dtype == "string"
        assert df["latitude"].dtype == "float64"
        assert df["longitude"].dtype == "float64"
        assert df["temperature"].dtype == "float64"
        assert df["humidity"].dtype == "float64"
        assert pd.api.types.is_datetime64_any_dtype(df["datetime_coleta"])
    
    def test_get_dataframe(self, sample_raw_data):
        """Testa recuperação do DataFrame transformado."""
        transformer = ClimateTransformer()
        
        # Deve lançar erro se chamar sem transformar dados
        with pytest.raises(ValueError):
            transformer.get_dataframe()
        
        # Após transformar, deve retornar o DataFrame
        transformer.transform_data(sample_raw_data)
        df = transformer.get_dataframe()
        assert isinstance(df, pd.DataFrame)


class TestClimateDataLoader:
    """Testes para o módulo de carregamento."""
    
    @pytest.fixture
    def sample_dataframe(self):
        """DataFrame de exemplo."""
        return pd.DataFrame({
            "city": ["São Paulo", "Rio de Janeiro"],
            "latitude": [-23.5505, -22.9068],
            "longitude": [-46.6333, -43.1729],
            "temperature": [25.5, 26.0],
            "humidity": [70, 72],
            "datetime_coleta": pd.to_datetime([
                "2024-01-01T00:00", 
                "2024-01-01T01:00"
            ])
        })
    
    def test_directories_created(self, tmp_path):
        """Testa se os diretórios são criados automaticamente."""
        loader = ClimateDataLoader(base_path=str(tmp_path / "data"))
        
        assert loader.raw_path.exists()
        assert loader.curated_path.exists()
    
    def test_save_raw_csv(self, tmp_path, sample_dataframe):
        """Testa salvamento em CSV."""
        loader = ClimateDataLoader(base_path=str(tmp_path / "data"))
        filepath = loader.save_raw_csv(sample_dataframe)
        
        assert Path(filepath).exists()
        assert filepath.endswith(".csv")
        
        # Verificar conteúdo
        df_loaded = pd.read_csv(filepath)
        assert len(df_loaded) == 2
    
    def test_save_curated_parquet(self, tmp_path, sample_dataframe):
        """Testa salvamento em Parquet."""
        loader = ClimateDataLoader(base_path=str(tmp_path / "data"))
        filepath = loader.save_curated_parquet(sample_dataframe)
        
        assert Path(filepath).exists()
        assert filepath.endswith(".parquet")
        
        # Verificar conteúdo
        df_loaded = pd.read_parquet(filepath)
        assert len(df_loaded) == 2
    
    def test_load_raw_csv_not_found(self, tmp_path):
        """Testa carregamento de CSV inexistente."""
        loader = ClimateDataLoader(base_path=str(tmp_path / "data"))
        
        with pytest.raises(FileNotFoundError):
            loader.load_raw_csv(filename="nao_existe.csv")
    
    def test_save_and_load_roundtrip(self, tmp_path, sample_dataframe):
        """Testa ciclo completo save -> load."""
        loader = ClimateDataLoader(base_path=str(tmp_path / "data"))
        
        # Salvar
        loader.save_raw_csv(sample_dataframe)
        loader.save_curated_parquet(sample_dataframe)
        
        # Carregar
        df_csv = loader.load_raw_csv()
        df_parquet = loader.load_curated_parquet()
        
        # Verificar
        assert len(df_csv) == len(sample_dataframe)
        assert len(df_parquet) == len(sample_dataframe)
        assert list(df_parquet.columns) == list(sample_dataframe.columns)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
