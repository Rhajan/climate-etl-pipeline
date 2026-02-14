"""
Script de inicialização rápida do projeto ETL de Clima.
Facilita instalação de dependências e execução do pipeline.
"""

import subprocess
import sys
import os
from pathlib import Path


def run_command(command, description):
    """
    Executa um comando e exibe o resultado.
    
    Args:
        command: Comando a executar
        description: Descrição do que está sendo feito
    """
    print(f"\n{'='*60}")
    print(f"▶ {description}")
    print(f"{'='*60}\n")
    
    try:
        result = subprocess.run(
            command,
            shell=True,
            check=True,
            capture_output=False
        )
        print(f"\n✓ {description} - OK")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n✗ Erro ao executar: {description}")
        print(f"Código de erro: {e.returncode}")
        return False


def install_requirements():
    """Instala as dependências do projeto."""
    if not Path("requirements.txt").exists():
        print("❌ Arquivo requirements.txt não encontrado!")
        return False
    
    return run_command(
        f"{sys.executable} -m pip install -r requirements.txt",
        "Instalando dependências..."
    )


def run_pipeline():
    """Executa o pipeline ETL."""
    return run_command(
        f"{sys.executable} src/pipeline.py",
        "Executando pipeline ETL..."
    )


def run_tests():
    """Executa os testes."""
    if not Path("test_pipeline.py").exists():
        print("⚠ Arquivo test_pipeline.py não encontrado!")
        return False
    
    # Primeiro, instala pytest se necessário
    subprocess.run(
        f"{sys.executable} -m pip install pytest pytest-mock -q",
        shell=True
    )
    
    return run_command(
        f"{sys.executable} -m pytest test_pipeline.py -v",
        "Executando testes..."
    )


def run_example():
    """Executa o script de exemplo."""
    if not Path("example_usage.py").exists():
        print("⚠ Arquivo example_usage.py não encontrado!")
        return False
    
    return run_command(
        f"{sys.executable} example_usage.py",
        "Executando exemplos de uso..."
    )


def show_menu():
    """Exibe o menu de opções."""
    print("\n" + "="*60)
    print("📊 ETL DADOS CLIMÁTICOS - OpenMeteo")
    print("="*60)
    print("\nOpções disponíveis:")
    print("  1. Instalar dependências")
    print("  2. Executar pipeline ETL")
    print("  3. Executar testes")
    print("  4. Executar exemplos")
    print("  5. Instalar + Executar Pipeline")
    print("  0. Sair")
    print()


def main():
    """Função principal com menu interativo."""
    os.chdir(Path(__file__).parent)
    
    while True:
        show_menu()
        choice = input("Escolha uma opção (0-5): ").strip()
        
        if choice == "0":
            print("\n👋 Até logo!")
            break
        elif choice == "1":
            install_requirements()
        elif choice == "2":
            run_pipeline()
        elif choice == "3":
            run_tests()
        elif choice == "4":
            run_example()
        elif choice == "5":
            if install_requirements():
                run_pipeline()
        else:
            print("\n❌ Opção inválida! Tente novamente.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠ Execução cancelada pelo usuário.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Erro: {e}")
        sys.exit(1)
