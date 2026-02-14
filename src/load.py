"""
Módulo de Carregamento - Salva dados em CSV (raw) e Parquet (curado)
"""
import pandas as pd
from pathlib import Path
import os


class ClimateDataLoader:
    """Carrega e salva dados climáticos em diferentes formatos."""
    
    def __init__(self, base_path: str = "data"):
        """
        Inicializa o carregador.
        
        Args:
            base_path: Caminho base para salvar os dados
        """
        self.base_path = Path(base_path)
        self.raw_path = self.base_path / "raw"
        self.curated_path = self.base_path / "curated"
        
        # Criar diretórios se não existirem
        self._create_directories()
    
    def _create_directories(self) -> None:
        """Cria os diretórios necessários se não existirem."""
        self.raw_path.mkdir(parents=True, exist_ok=True)
        self.curated_path.mkdir(parents=True, exist_ok=True)
        print(f"Diretórios configurados: {self.base_path}")
    
    def save_raw_csv(self, df: pd.DataFrame, filename: str = "climate_raw.csv") -> str:
        """
        Salva dados brutos em formato CSV.
        
        Args:
            df: DataFrame a ser salvo
            filename: Nome do arquivo CSV
            
        Returns:
            Caminho do arquivo salvo
        """
        filepath = self.raw_path / filename
        
        df.to_csv(filepath, index=False, encoding="utf-8")
        file_size = os.path.getsize(filepath) / 1024  # Tamanho em KB
        
        print(f"✓ Dados salvos em CSV: {filepath}")
        print(f"  Tamanho: {file_size:.2f} KB")
        
        return str(filepath)
    
    def save_curated_parquet(self, df: pd.DataFrame, filename: str = "climate_curated.parquet") -> str:
        """
        Salva dados curados em formato Parquet.
        
        Args:
            df: DataFrame a ser salvo
            filename: Nome do arquivo Parquet
            
        Returns:
            Caminho do arquivo salvo
        """
        filepath = self.curated_path / filename
        
        df.to_parquet(filepath, engine="pyarrow", index=False, compression="snappy")
        file_size = os.path.getsize(filepath) / 1024  # Tamanho em KB
        
        print(f"✓ Dados salvos em Parquet: {filepath}")
        print(f"  Tamanho: {file_size:.2f} KB")
        
        return str(filepath)
    
    def load_raw_csv(self, filename: str = "climate_raw.csv") -> pd.DataFrame:
        """
        Carrega dados brutos do CSV.
        
        Args:
            filename: Nome do arquivo CSV
            
        Returns:
            DataFrame carregado
        """
        filepath = self.raw_path / filename
        
        if not filepath.exists():
            raise FileNotFoundError(f"Arquivo não encontrado: {filepath}")
        
        df = pd.read_csv(filepath)
        print(f"✓ Dados carregados do CSV: {filepath}")
        
        return df
    
    def load_curated_parquet(self, filename: str = "climate_curated.parquet") -> pd.DataFrame:
        """
        Carrega dados curados do Parquet.
        
        Args:
            filename: Nome do arquivo Parquet
            
        Returns:
            DataFrame carregado
        """
        filepath = self.curated_path / filename
        
        if not filepath.exists():
            raise FileNotFoundError(f"Arquivo não encontrado: {filepath}")
        
        df = pd.read_parquet(filepath, engine="pyarrow")
        print(f"✓ Dados carregados do Parquet: {filepath}")
        
        return df
    
    def save_data(self, df: pd.DataFrame) -> tuple:
        """
        Salva os dados em ambos os formatos.
        
        Args:
            df: DataFrame a ser salvo
            
        Returns:
            Tupla com caminhos dos arquivos salvos (csv_path, parquet_path)
        """
        print("\n--- Salvando dados ---")
        csv_path = self.save_raw_csv(df)
        parquet_path = self.save_curated_parquet(df)
        print()
        
        return csv_path, parquet_path
