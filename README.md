# Exercícios de Álgebra Linear

Este repositório reúne materiais de estudo, exercícios teóricos e códigos desenvolvidos para a disciplina de Álgebra Linear.

## Conteúdo do repositório

### Aulas

| Material | Conteúdo |
| --- | --- |
| [Aula 1](Aula%201%20(FALTEI)) | Pequeno resumo de Geometria Analítica |
| [Aula 2](Aula%202) | Norma de vetores |
| [Aula 3](Aula%203) | Desvio padrão, média e RMS |
| Aula 4 / Lista 4 | Exercício em Python e lista teórica |
| [Aula 5](Aula%205) | Funções lineares e modelo de regressão |
| [Aula 6](Aula%206) | Independência e dependência linear |
| [Aula 7](Aula%207%20(Matrizes)) | Matrizes |
| [Aula 8](Aula%208) | Aula 8 e Lista 8 |
| [Espaço Vetorial](Espa%C3%A7o%20Vetorial%20(Aula%20Extra)) | Espaço vetorial — aula extra |

Os materiais estão disponíveis nos formatos PDF e Xournal++ (`.xopp`).

### Listas teóricas

- [Lista 1](Listas%20Te%C3%B3ricas/Lista%201)
- [Lista 2](Listas%20Te%C3%B3ricas/Lista%202)
- [Lista 3](Listas%20Te%C3%B3ricas/Lista%203)
- [Lista 4](Listas%20Te%C3%B3ricas/Lista%204)
- [Lista 5](Listas%20Te%C3%B3ricas/Lista%205%20(Muito%20Incompleta))
- [Lista 6](Listas%20Te%C3%B3ricas/Lista%206)
- [Lista 7](Listas%20Te%C3%B3ricas/Lista%207)
- [Resolução da P1](<Listas Teóricas/Resolução p1.pdf>)

Cada lista possui arquivos PDF e editáveis em Xournal++.

### Exercício em Python

O arquivo [`Lista 4.py`](Lista%204.py) executa automaticamente dois exercícios:

1. Converte latitudes e longitudes de cidades em vetores tridimensionais a partir da superfície aproximada da Terra.
2. Compara indicadores econômicos padronizados do Brasil com os de Estados Unidos, China, Alemanha, Japão, França, Reino Unido e Canadá.

No primeiro exercício, são calculados vetores para São Paulo, Nova York, Tóquio, Sydney e Londres. O programa também calcula distâncias euclidianas entre São Paulo e as demais cidades.

No segundo exercício, são utilizados os indicadores de PIB, população, inflação e desemprego. Os dados são padronizados por variável e a distância euclidiana e a matriz de correlação são usadas nas comparações.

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
