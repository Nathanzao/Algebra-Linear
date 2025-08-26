import numpy as np
import math

# Raio da Terra (km)
R = 6367.5

def vetor_posicao(lat, lon):
    """
    Calcula o vetor posição 3D de uma cidade
    a partir da latitude e longitude em graus.
    """
    lat_rad = np.radians(lat)
    lon_rad = np.radians(lon)


    x = R * np.cos(lat_rad) * np.cos(lon_rad)
    y = R * np.cos(lat_rad) * np.sin(lon_rad)
    z = R * np.sin(lat_rad)


    return np.array([x, y, z])

def distancia_superficie_da_terra(la1, lo1, la2, lo2):
    vetor_a = vetor_posicao(la1, lo1)
    vetor_b = vetor_posicao(la2, lo2)

    cos_angulo = np.dot(vetor_a, vetor_b) / (np.linalg.norm(vetor_a) * np.linalg.norm(vetor_b))
    angulo = np.arccos(cos_angulo)

    return angulo

def exercicio1():

    arraySP = vetor_posicao(-23.5505, -46.6333)
    print(f"Array formado com base em São Paulo: {arraySP}")

    arrayNY = vetor_posicao(40.7128, -740060)
    print(f"Array formado com base em Nova York: {arrayNY}")

    arrayTK = vetor_posicao(35.6895, 139.6917)
    print(f"Array formado com base em Tokyo: {arrayTK}")

    arraySY = vetor_posicao(-33.8688, 151.2093)
    print(f"Array formado com base em Sydney: {arraySY}")

    arrayLD = vetor_posicao(51.5074, -0.1278)
    print(f"Array formado com base em Londres: {arrayLD}")

    print("\nCalculando as distancias entre SP e cada uma das cidades:\n")

    x1, y1, z1 = arraySP
    x2, y2, z2 = arrayNY
    raiz_quadrada = math.sqrt(((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2))
    print(f"Distancia SP e NY: {raiz_quadrada}")

    x2, y2, z2 = arrayTK
    raiz_quadrada = math.sqrt(((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2))
    print(f"Distancia SP e TK: {raiz_quadrada}")

    x2, y2, z2 = arraySY
    raiz_quadrada = math.sqrt(((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2))
    print(f"Distancia SP e SY: {raiz_quadrada}")

    x2, y2, z2 = arrayLD
    raiz_quadrada = math.sqrt(((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2))
    print(f"Distancia SP e LD: {raiz_quadrada}")

    x = distancia_superficie_da_terra(-23.5505, -46.6333, 40.7128, -740060) * R

    print(f"\n\nDistancia SP e NY na superficie da terra: {x}") #Um exemplo apenas, mas está funcionando.


def exercicio2():
    #MODELO: PIB, POPULACAO, INFLACAO, DESEMPREGO

    info = {
        "vetorEUA": np.array([21.4, 331, 2.1, 3.7]),
        "vetorCHINA": np.array([14.3, 1439, 2.9, 3.8]),
        "vetorALEMANHA": np.array([3.8, 83, 1.4, 3.2]),
        "vetorJAPAO": np.array([4.9, 126, 0.5, 2.8]),
        "vetorFRANCA": np.array([2.6, 67, 1.8, 8.1]),
        "vetorREINOUNIDO": np.array([2.8, 67, 2.5, 4.1]),
        "vetorCANADA": np.array([1.7, 38, 1.9, 5.7])
    }

    vetor_brasil = np.array([2.1, 213, 3.2, 11.2])

    print("Semelhancas entre o Brasil e os outros paises (sem padronizacao): \n")

    for key, value in info.items():
        semelhanca = np.linalg.norm(vetor_brasil - value)
        print(f"Semelhanca de BRASIL e {key}: {semelhanca}")

    #Vamos fazer a padronização e exibir os dados padronizados.

    matriz = np.array(list(info.values()))
    matriz_padronizada = (matriz - matriz.mean(axis = 0)) / matriz.std(axis = 0) #AXIS = 0, é a coluna.
    vetor_brasil_padronizado = (vetor_brasil - matriz.mean(axis = 0)) / matriz.std(axis = 0)

    print(f"\n\nMatriz padronizada: \n{matriz_padronizada}")
    print(f"\n\nFaremos agora a verificacao da semelhanca com os valores padronizados: ")

    for key, value in zip(info.keys(), matriz_padronizada):
        semelhanca = np.linalg.norm(vetor_brasil_padronizado - value)
        print(f"Brasil - {key}: {semelhanca}")

    #Quanto menor o valor melhor = mais semelhante. Faremos a matriz de correlação agora.

    correlacao = np.corrcoef(matriz_padronizada, rowvar = True)
    print(f"\n\nCorrelacao da matriz padronizada: \n\n{correlacao}")

exercicio1()
print("\n\n")
exercicio2()
print("\n\n")
