# Exercícios de Álgebra Linear

Este repositório contém um exercício Python sobre vetores em coordenadas geográficas e vetores econômicos. O programa utiliza operações lineares para comparar posições, distâncias e indicadores de países.

## Conteúdo

O arquivo `Lista 4.py` executa automaticamente dois exercícios:

1. Converte latitudes e longitudes de cidades em vetores tridimensionais a partir da superfície aproximada da Terra.
2. Compara um vetor com indicadores econômicos do Brasil a vetores correspondentes a outros países.

No primeiro exercício, são calculados vetores para São Paulo, Nova York, Tóquio, Sydney e Londres. O programa também calcula distâncias euclidianas entre São Paulo e as demais cidades.

No segundo exercício, os dados são padronizados por variável e a distância euclidiana é utilizada para comparar o Brasil com Estados Unidos, China, Alemanha, Japão, França, Reino Unido e Canadá.

## Tecnologias

- Python;
- NumPy;
- `math` da biblioteca padrão.

## Instalação

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install numpy
```

## Execução

```bash
python3 "Lista 4.py"
```
