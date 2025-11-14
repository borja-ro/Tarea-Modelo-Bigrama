# Modelo de Predicción de Palabras (Bigramas) — Tarea MIA

Este proyecto implementa un modelo sencillo de **bigramas** en Python para predecir la palabra más probable que sigue a otra dentro de un texto introducido por el usuario.  

---

# ¿Qué hace este programa?

1. Pide al usuario un texto libre con signos de puntuación.
2. Limpia el texto:
   - Convierte a minúsculas.
   - Elimina signos de puntuación.
   - Normaliza espacios múltiples.
3. Muestra el texto original y el texto limpio en paneles Rich.
4. Construye un modelo de bigramas usando `defaultdict` + `Counter`.
5. Permite al usuario introducir palabras para predecir la siguiente.
6. Muestra predicciones y avisos con colores y paneles.
7. Se sale escribiendo `/fin`.

---

#  Requisitos previos

Este proyecto puede ejecutarse en cualquier instalación estándar de Python, pero se recomienda trabajar dentro de un entorno **conda**.

---

#  Instalación usando Conda

## 1 Crear un entorno conda

```bash
conda create -n bigramas python=3.11 -y
```

## 2 Activar el entorno

```bash
conda activate bigramas
```

## 3 Instalar dependencias necesarias

```bash
conda install -c conda-forge rich -y
```

> `re` y `collections` vienen incluidos en Python, no requieren instalación.

## 4 (Opcional pero recomendado) Crear el entorno automáticamente con `environment.yml`

Si prefieres no instalar manualmente las dependencias, este proyecto incluye un archivo `environment.yml`.

Para crear el entorno directamente:

```bash
conda env create -f environment.yml
conda activate bigramas
```

Con esto tendrás exactamente las versiones necesarias (Python 3.11 y Rich).

---

#  Dependencias del proyecto

| Paquete | Uso |
|--------|------|
| **rich** | Colores, paneles y formato visual enriquecido |
| **re** (nativo) | Limpieza de texto con expresiones regulares |
| **collections.Counter** (nativo) | Contar apariciones de palabras |
| **collections.defaultdict** (nativo) | Modelo de bigramas |

---

# ▶ Ejecutar el programa

Una vez dentro del entorno conda:

```bash
python main.py
```
(en windows)

```bash
python3 main.py
```
(en mac)

---

# Ejemplo de salida

```
=== TEXTO ORIGINAL INTRODUCIDO ===
Hola, qué tal estás?

╭────────── TEXTO LIMPIO USADO PARA EL MODELO ──────────╮
│ hola qué tal estás                                    │
╰───────────────────────────────────────────────────────╯

Ya he creado el modelo. Vamos a predecir palabras.
(Para salir del programa, escribe /fin)
```

---

# Diagrama de flujo del programa

```text
Usuario introduce texto
        |
        v
Limpieza del texto
- minúsculas
- regex (quitar signos)
- normalizar espacios
        |
        v
Texto limpio (panel Rich)
        |
        v
Construcción del modelo de bigramas
- defaultdict(Counter)
        |
        v
Bucle de predicción
        |
        +--> Palabra NO está en el modelo
        |        |
        |        v
        |   Panel de aviso (rojo)
        |        |
        |        +----> vuelve a pedir palabra
        |
        +--> Palabra SÍ está en el modelo
                 |
                 v
           Panel de predicción (amarillo)
                 |
                 +----> vuelve a pedir palabra

Si el usuario escribe '/fin' en cualquier momento:
        |
        v
Panel de despedida (azul) y fin del programa
```
---

---

Ejercicio realizado por **Borja Ramos Oliva** para la asignatura **Modelos de Inteligencia Artificial**, escríbeme si tienes alguna sugerencia.
3792001@alu.murciaeduca.es

---
