"""
Módulo Pipeline - Orquestra o fluxo ETL completo
"""
import sys
from pathlib import Path

# Adicionar src ao path
sys.path.insert(0, str(Path(__file__).parent))

from extract import OpenMeteoExtractor
from transform import ClimateTransformer
from load import ClimateDataLoader
import logging
from datetime import datetime


# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class ClimateETLPipeline:
    """Orquestra o pipeline ETL de clima."""
    
    def __init__(self, base_data_path: str = "data"):
        """
        Inicializa o pipeline.
        
        Args:
            base_data_path: Caminho base para salvar dados
        """
        self.extractor = OpenMeteoExtractor()
        self.transformer = ClimateTransformer()
        self.loader = ClimateDataLoader(base_data_path)
        self.start_time = None
        self.end_time = None
    
    def run(self) -> dict:
        """
        Executa o pipeline ETL completo.
        
        Returns:
            Dicionário com informações sobre a execução
        """
        self.start_time = datetime.now()
        
        print("=" * 60)
        print("INICIANDO PIPELINE ETL - DADOS CLIMÁTICOS")
        print("=" * 60)
        print()
        
        try:
            # Etapa 1: Extract
            print("[1/3] EXTRACT: Coletando dados da API Open-Meteo...")
            print("-" * 60)
            raw_data = self.extractor.extract_all_cities()
            
            if not raw_data:
                raise ValueError("Nenhum dado foi coletado. Verifique a conexão com a API.")
            
            print()
            
            # Etapa 2: Transform
            print("[2/3] TRANSFORM: Normalizando e curando os dados...")
            print("-" * 60)
            df = self.transformer.transform_data(raw_data)
            self.transformer.show_sample(n=10)
            print()
            
            # Etapa 3: Load
            print("[3/3] LOAD: Salvando dados em CSV e Parquet...")
            print("-" * 60)
            csv_path, parquet_path = self.loader.save_data(df)
            
            # Estatísticas finais
            self.end_time = datetime.now()
            execution_time = (self.end_time - self.start_time).total_seconds()
            
            print("=" * 60)
            print("PIPELINE CONCLUÍDO COM SUCESSO!")
            print("=" * 60)
            print(f"Tempo total de execução: {execution_time:.2f} segundos")
            print(f"Total de registros processados: {len(df)}")
            print(f"Total de cidades: {df['city'].nunique()}")
            print(f"\nArquivos gerados:")
            print(f"  - CSV (Raw):     {csv_path}")
            print(f"  - Parquet (Curated): {parquet_path}")
            print()
            
            return {
                "status": "success",
                "total_records": len(df),
                "total_cities": df['city'].nunique(),
                "execution_time": execution_time,
                "csv_path": csv_path,
                "parquet_path": parquet_path,
                "timestamp": self.end_time.isoformat()
            }
            
        except Exception as e:
            self.end_time = datetime.now()
            execution_time = (self.end_time - self.start_time).total_seconds()
            
            print()
            print("=" * 60)
            print("ERRO NA EXECUÇÃO DO PIPELINE!")
            print("=" * 60)
            print(f"Erro: {str(e)}")
            print(f"Tempo até erro: {execution_time:.2f} segundos")
            print()
            
            logger.error(f"Erro no pipeline: {str(e)}", exc_info=True)
            
            return {
                "status": "error",
                "error": str(e),
                "execution_time": execution_time,
                "timestamp": self.end_time.isoformat()
            }


def main():
    """Função principal para executar o pipeline."""
    pipeline = ClimateETLPipeline(base_data_path="data")
    result = pipeline.run()
    
    # Retornar código de saída apropriado
    return 0 if result["status"] == "success" else 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
