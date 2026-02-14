# ETL Dados Climáticos - Open-Meteo

## 📋 Objetivo do Projeto

Este projeto implementa um **pipeline ETL (Extract, Transform, Load)** que consome dados públicos de clima em tempo real da API **Open-Meteo** e os processa em dois formatos: CSV (camada raw) e Parquet (camada curada).

O objetivo é servir como exemplo de um projeto profissional de **Data Engineering** com arquitetura bem organizada e boas práticas de desenvolvimento.

## 🏗️ Arquitetura do Pipeline

```
┌─────────────────────────────────────────────────────────┐
│                    OPEN-METEO API                       │
│    (Dados Climáticos Públicos - Sem Autenticação)       │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
      ┌────────────────────────────────────┐
      │  EXTRACT (src/extract.py)          │
      │  ├─ Múltiplas cidades brasileiras  │
      │  ├─ Requisições HTTP               │
      │  └─ Dados horários de clima        │
      └────────────────┬─────────────────┘
                       │
                       ▼
      ┌────────────────────────────────────┐
      │  TRANSFORM (src/transform.py)      │
      │  ├─ Normalização de dados          │
      │  ├─ Tipagem de colunas             │
      │  ├─ Conversão de datetime          │
      │  └─ Validação e limpeza            │
      └────────────────┬─────────────────┘
                       │
                       ▼
      ┌────────────────────────────────────┐
      │  LOAD (src/load.py)                │
      │  ├─ Salvar em CSV (raw)            │
      │  └─ Salvar em Parquet (curado)     │
      └────────────────┬─────────────────┘
                       │
        ┌──────────────┴──────────────┐
        ▼                             ▼
┌──────────────────┐          ┌──────────────────────┐
│ data/raw/        │          │ data/curated/        │
│ climate_raw.csv  │          │ climate_curated.     │
│                  │          │ parquet              │
└──────────────────┘          └──────────────────────┘
```

### Fluxo de Dados

1. **EXTRACT**: Coleta dados horários de temperatura e umidade de 5 cidades brasileiras
2. **TRANSFORM**: Normaliza o JSON retornado em um DataFrame pandas estruturado
3. **LOAD**: Persiste os dados em dois formatos diferentes para diferentes usos

## 📁 Estrutura de Diretórios

```
etl-clima/
├── src/
│   ├── extract.py          # Extrai dados da API Open-Meteo
│   ├── transform.py        # Normaliza e cura os dados
│   ├── load.py             # Salva em CSV e Parquet
│   └── pipeline.py         # Orquestra todo o fluxo ETL
├── data/
│   ├── raw/
│   │   └── climate_raw.csv       # Dados brutos em CSV
│   └── curated/
│       └── climate_curated.parquet # Dados curados em Parquet
├── requirements.txt        # Dependências Python
├── README.md               # Este arquivo
└── .gitignore              # Git ignore (opcional)
```

## 🔄 Dados Coletados

O pipeline coleta as seguintes informações para cada cidade:

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `city` | string | Nome da cidade |
| `latitude` | float | Latitude das coordenadas |
| `longitude` | float | Longitude das coordenadas |
| `temperature` | float | Temperatura em °C |
| `humidity` | float | Umidade relativa do ar em % |
| `datetime_coleta` | datetime | Data e hora da coleta |

### Cidades Coletadas

- São Paulo (-23.5505, -46.6333)
- Rio de Janeiro (-22.9068, -43.1729)
- Belo Horizonte (-19.9167, -43.9345)
- Salvador (-12.9789, -38.5069)
- Brasília (-15.7942, -47.8822)

## 🚀 Como Rodar o Projeto Localmente

### Pré-requisitos

- Python 3.8+
- pip (gerenciador de pacotes Python)
- Conexão com a internet (para acessar a API Open-Meteo)

### Instalação

1. **Clone ou navegue para o diretório do projeto:**
   ```bash
   cd etl-clima
   ```

2. **Crie um ambiente virtual (recomendado):**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # Linux/Mac
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

### Execução

Para executar o pipeline completo:

```bash
python src/pipeline.py
```

#### Saída esperada:

```
============================================================
INICIANDO PIPELINE ETL - DADOS CLIMÁTICOS
============================================================

[1/3] EXTRACT: Coletando dados da API Open-Meteo...
------------------------------------------------------------
Iniciando extração de dados das cidades...
Extraindo dados de São Paulo...
Extraindo dados de Rio de Janeiro...
[...]

[2/3] TRANSFORM: Normalizando e curando os dados...
------------------------------------------------------------
Iniciando transformação dos dados...

Amostra dos dados (primeiras 10 linhas):
[...]

[3/3] LOAD: Salvando dados em CSV e Parquet...
------------------------------------------------------------
✓ Dados salvos em CSV: data/raw/climate_raw.csv
✓ Dados salvos em Parquet: data/curated/climate_curated.parquet

============================================================
PIPELINE CONCLUÍDO COM SUCESSO!
============================================================
Tempo total de execução: 2.34 segundos
Total de registros processados: 120
Total de cidades: 5
```

## 📊 Usando os Dados Gerados

### Carregar dados do CSV (raw):

```python
import pandas as pd

df_raw = pd.read_csv('data/raw/climate_raw.csv')
print(df_raw.head())
```

### Carregar dados do Parquet (curado):

```python
import pandas as pd

df_curated = pd.read_parquet('data/curated/climate_curated.parquet')
print(df_curated.head())
```

## 🔧 Detalhes Técnicos

### Módulos Principais

#### `extract.py`
- Classe `OpenMeteoExtractor`
- Faz requisições HTTP para a API Open-Meteo
- Coleta dados horários de temperatura e umidade
- Suporta múltiplas cidades com coordenadas diferentes

#### `transform.py`
- Classe `ClimateTransformer`
- Normaliza dados JSON em estrutura tabular
- Converte tipos de dados apropriadamente
- Aplica lógica de curação (ordenação, validação)

#### `load.py`
- Classe `ClimateDataLoader`
- Cria diretórios automaticamente
- Salva em CSV com encoding UTF-8
- Salva em Parquet com compressão Snappy
- Valida existência de arquivos na leitura

#### `pipeline.py`
- Classe `ClimateETLPipeline`
- Orquestra todo o fluxo ETL
- Trata erros e fornece logging
- Retorna estatísticas de execução

### API Open-Meteo

A API Open-Meteo é uma API pública e gratuita que fornece:
- ✅ Sem autenticação necessária
- ✅ Dados climáticos históricos e previsões
- ✅ Múltiplos pontos de coleta (lat/lon)
- ✅ Respostas em JSON

**Endpoint utilizado:** `https://api.open-meteo.com/v1/forecast`

**Parâmetros:**
- `latitude`, `longitude`: Coordenadas do local
- `hourly`: Variáveis horárias (`temperature_2m`, `relative_humidity_2m`)
- `timezone`: Fuso horário (America/Sao_Paulo)

## 📈 Próximas Melhorias

- [ ] Adicionar logging estruturado (arquivo de log)
- [ ] Implementar testes unitários
- [ ] Adicionar validação Schema (Great Expectations)
- [ ] Criar containerização Docker
- [ ] Implementar agendamento com Apache Airflow
- [ ] Adicionar análises exploratórias (EDA)
- [ ] Implementar versionamento de dados
- [ ] Adicionar cache de requisições

## 📝 Licença

Este projeto é de código aberto e disponível para fins educacionais e comerciais.

## 👨‍💻 Autor

Projeto desenvolvido como exemplo de ETL profissional para portfólio de Data Engineering.

---

**Última atualização:** Fevereiro 2026
