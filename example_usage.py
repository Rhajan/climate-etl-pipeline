"""
Script de exemplo para usar os módulos do ETL de forma individual.
Útil para exploração e desenvolvimento.
"""

from src.extract import OpenMeteoExtractor
from src.transform import ClimateTransformer
from src.load import ClimateDataLoader
import pandas as pd


def example_extract_only():
    """Exemplo 1: Apenas extração de dados."""
    print("\n=== EXEMPLO 1: APENAS EXTRAÇÃO ===\n")
    
    extractor = OpenMeteoExtractor()
    data = extractor.extract_all_cities()
    
    print(f"\nDados coletados para {len(data)} cidades")
    print(f"Primeira cidade: {data[0]['city']}")
    print(f"Horas disponíveis: {len(data[0]['hourly']['time'])}")


def example_extract_transform():
    """Exemplo 2: Extração e transformação."""
    print("\n=== EXEMPLO 2: EXTRAÇÃO + TRANSFORMAÇÃO ===\n")
    
    extractor = OpenMeteoExtractor()
    raw_data = extractor.extract_all_cities()
    
    transformer = ClimateTransformer()
    df = transformer.transform_data(raw_data)
    
    print(f"\nDataFrame criado com {len(df)} registros")
    print(f"Colunas: {list(df.columns)}")
    print(f"Tipos de dados:\n{df.dtypes}")


def example_full_pipeline():
    """Exemplo 3: Pipeline completo."""
    print("\n=== EXEMPLO 3: PIPELINE COMPLETO ===\n")
    
    # Extrair
    extractor = OpenMeteoExtractor()
    raw_data = extractor.extract_all_cities()
    
    # Transformar
    transformer = ClimateTransformer()
    df = transformer.transform_data(raw_data)
    
    # Carregar
    loader = ClimateDataLoader()
    loader.save_data(df)
    
    # Verificar
    print("\nVerificando arquivos salvos...")
    df_csv = loader.load_raw_csv()
    print(f"CSV carregado: {len(df_csv)} registros")
    
    df_parquet = loader.load_curated_parquet()
    print(f"Parquet carregado: {len(df_parquet)} registros")


def example_data_analysis():
    """Exemplo 4: Análise dos dados salvos."""
    print("\n=== EXEMPLO 4: ANÁLISE DOS DADOS ===\n")
    
    loader = ClimateDataLoader()
    df = loader.load_curated_parquet()
    
    print(f"\nResumo estatístico por cidade:")
    print(df.groupby('city')[['temperature', 'humidity']].agg(['min', 'mean', 'max']))
    
    print(f"\nTemperatura média geral: {df['temperature'].mean():.2f}°C")
    print(f"Umidade média geral: {df['humidity'].mean():.2f}%")
    
    print(f"\nCidade mais quente (média):")
    city_temps = df.groupby('city')['temperature'].mean().sort_values(ascending=False)
    print(f"{city_temps.index[0]}: {city_temps.values[0]:.2f}°C")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("EXEMPLOS DE USO DO PIPELINE ETL")
    print("="*60)
    
    try:
        # Descomente a função desejada:
        example_extract_only()
        # example_extract_transform()
        # example_full_pipeline()
        # example_data_analysis()
        
    except Exception as e:
        print(f"Erro ao executar exemplo: {e}")
        import traceback
        traceback.print_exc()
