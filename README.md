# Caminando en Escalera con Programación Dinámica

Este proyecto implementa un programa en Python que calcula la cantidad de formas distintas de llegar al último escalón de una escalera de tamaño N, permitiendo avanzar 1, 2 o 3 escalones en cada paso. Además del conteo total mediante programación dinámica, también se generan todas las combinaciones válidas de pasos que suman exactamente N.

## Descripción del Problema

Se desea determinar cuántas formas existen para llegar exactamente al escalón N de una escalera, usando únicamente:

- Saltos de 1 escalón
- Saltos de 2 escalones
- Saltos de 3 escalones

El cálculo se realiza mediante una técnica eficiente basada en la construcción progresiva de una tabla de resultados.

También se listan todas las posibles secuencias de pasos que permiten alcanzar N sin excederlo.

## Método Utilizado

Se emplea Programación Dinámica utilizando tabulación (bottom-up). La relación utilizada es:

dp[i] = dp[i-1] + dp[i-2] + dp[i-3]


La idea consiste en construir el valor final dp[N] a partir de los resultados ya calculados para los escalones anteriores.


## Datos de Ejemplo

Para validar el funcionamiento se consideran los siguientes valores de entrada:

N = 1 -> 1 forma -> (1)
N = 2 -> 2 formas -> (1,1), (2)
N = 3 -> 4 formas -> (1,1,1), (1,2), (2,1), (3)
N = 4 -> 7 formas -> (1,1,1,1), (1,1,2), (1,2,1), (2,1,1), (2,2), (1,3), (3,1)



## Funciones Implementadas


### contar_formas_escalera(n)
Construye la tabla de programación dinámica y retorna la cantidad total de formas posibles para llegar al escalón n.


### combos_escalera(meta, actual, guardadas)
Genera todas las combinaciones de pasos de 1, 2 o 3 que suman exactamente meta.


## Objetivo del Proyecto

El contenido tiene como finalidad mostrar el uso de técnicas de programación dinámica para resolver problemas basados en conteo de combinaciones y procesos secuenciales, utilizando un enfoque iterativo y recursivo de manera complementaria.
