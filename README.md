# Guía de Prácticas #01 — Estructura de Datos (UEA)

*Asignatura:* Estructura de Datos (UEA-L-UFB-032)  
*Unidad I:* Tipos de datos  
*Sistema seleccionado:* C. Aportes de una asociación de empleados[span_1](start_span)[span_1](end_span)[span_2](start_span)[span_2](end_span)

## Descripción del proyecto
Aplicación desarrollada en Python bajo un enfoque de Programación Orientada a Objetos (POO) para registrar, visualizar, consultar por criterio y generar reportes matriciales de los aportes mensuales de los integrantes de una asociación[span_3](start_span)[span_3](end_span)[span_4](start_span)[span_4](end_span)[span_5](start_span)[span_5](end_span).

## Estructuras y características implementadas
* *Clases encapsuladas (modelos.py):* RegistroAporte y GestorAsociacion con atributos privados y validaciones mediante propiedades (@property).
* *Vector y matriz:* almacenamiento de registros en lista/vector y organización de aportes por integrante y mes en una matriz bidimensional (integrante x mes)[span_6](start_span)[span_6](end_span)[span_7](start_span)[span_7](end_span).
* *Tipos de datos y conversiones:* uso de str, int, float y bool, con conversión explícita de entradas (int(), float()) y control de excepciones (ValueError)[span_8](start_span)[span_8](end_span).
* *Menú interactivo (main.py):* opciones para registrar, visualizar, consultar por un criterio, mostrar matriz/reporte de resumen y salir[span_9](start_span)[span_9](end_span).

## Requisitos y ejecución
1. Tener instalado *Python 3* en el equipo.
2. Abrir una terminal o consola dentro de la carpeta del proyecto (practica01_estructura_datos)[span_10](start_span)[span_10](end_span).
3. Ejecutar el programa con:

bash
python main.py