# Oil Analysis API

## Overview
This project is a decision support system designed to analyze oil sample data and predict the oil condition (`status_oleo`) based on sample measurements.

## Features
- Predicts oil condition (Normal / Observação)
- Calculates a severity score based on multiple indicators
- Provides diagnostic reasons for the classification
- Exposes functionality through a FastAPI REST API

## How it Works
The system uses a rule-based scoring model that evaluates:
- Wear indicators (e.g., Iron, PQ Index)
- Contamination (e.g., Silicon, Sodium)
- Oil degradation (e.g., visual analysis, water content)

Each parameter contributes to a final score, which determines the oil condition and its severity.

## Example Input
```json
{
  "ferro": 120,
  "cobre": 2,
  "silicio": 10,
  "sodio": 3,
  "pq_index": 35,
  "kf_volumetrico": 180,
  "visual": "Turva"
}

----- ----- ----- ----- ----- ----- ----- ----- 

# API de Análise de Óleo

## Visão Geral
Este projeto é um sistema de apoio à decisão que analisa dados de amostras de óleo e prevê a condição do óleo (`status_oleo`) com base em medições das amostras.

## Funcionalidades
- Predição da condição do óleo (Normal / Observação)
- Cálculo de um score de severidade baseado em múltiplos indicadores
- Geração de razões diagnósticas para a classificação
- Exposição da lógica através de uma API REST com FastAPI

## Como Funciona
O sistema utiliza um modelo baseado em regras (rule-based) que avalia:
- Indicadores de desgaste (ex: Ferro, PQ Index)
- Contaminação (ex: Silício, Sódio)
- Degradação do óleo (ex: análise visual, presença de água)

Cada variável contribui para um score final, que determina a condição do óleo e o nível de severidade.

## Exemplo de Entrada
```json
{
  "ferro": 120,
  "cobre": 2,
  "silicio": 10,
  "sodio": 3,
  "pq_index": 35,
  "kf_volumetrico": 180,
  "visual": "Turva"
}