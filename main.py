#
##
### PROGRAMA DE PREDICCIÓN DE PALABRAS BASADO EN TEXTO INTRODUCIDO POR EL USUARIO
### Hecho por Borja Ramos Oliva, para la tarea de Modelos de Inteligencia Artificial

import re # para operaciones con expresiones regulares
from collections import defaultdict, Counter # para el modelo de predicción
from rich import print # para imprimir con colores y estilos
from rich.panel import Panel # para mostrar paneles con texto

comando_para_finalizar_programa = "/fin" 

### PEDIMOS EL TEXTO AL USUARIO
texto_original = input("Por favor, escribe un texto con mayúsculas y signos de puntuación:\n> ") 

### LIMPIAMOS EL TEXTO
texto_limpio = texto_original.lower() # pasamos a minúsculas
texto_limpio = re.sub(r"[^\w\sáéíóúüñ]", " ", texto_limpio)  # deja letras, números, espacios y acentos
texto_limpio = re.sub(r"\s+", " ", texto_limpio).strip() # pasamos espacios múltiples a uno solo y quitamos espacios al inicio y final

### MOSTRAMOS LOS TEXTOS
print("\n[bold blue]=== TEXTO ORIGINAL INTRODUCIDO ===[/bold blue]")
print(texto_original)
print()
print(Panel(f"[blue]{texto_limpio}[/blue]",
            title="[bold cyan]TEXTO LIMPIO USADO PARA EL MODELO[/bold cyan]",
            border_style="cyan"))

### CREAMOS EL MODELO DE PREDICCIÓN
palabras = texto_limpio.split() # separamos en palabras
modelo = defaultdict(Counter) # modelo[palabra_actual] = Counter({siguiente_palabra: frecuencia, ...})

for actual, siguiente in zip(palabras, palabras[1:]): # recorremos pares de palabras
    modelo[actual][siguiente] += 1 # contamos la frecuencia de la siguiente palabra

print("\n[green]Ya he creado el modelo. Vamos a predecir palabras.[/green]")
print(f"(Para salir del programa, escribe [yellow]{comando_para_finalizar_programa}[/yellow])")

### BUCLE DE PREDICCIÓN 
while True:
    print()
    print("Escribe una palabra del texto para predecir la siguiente.")
    print(f"Comando para salir: {comando_para_finalizar_programa}")

    palabra = input("> ").strip().lower() # pedimos palabra y limpiamos espacios y mayúsculas

    if palabra == comando_para_finalizar_programa: 
        print(Panel("👋 Adiós !!!",
                    title="[bold blue]Fin del programa[/bold blue]",
                    border_style="blue"))
        break

    if not palabra:
        continue  # si solo pulsa Enter, volvemos a preguntar

    siguientes = modelo.get(palabra) # obtenemos las palabras que siguen a la palabra dada

    if not siguientes: 
        print(Panel("La palabra que has puesto no está en el texto! Inténtalo de nuevo.",
                    title="[bold red]Aviso[/bold red]",
                    border_style="red"))
    else:
        siguiente_mas_probable = siguientes.most_common(1)[0][0]  # obtenemos la palabra más probable porque most_common(1) devuelve [(palabra, conteo)]
        print(Panel(f"La siguiente palabra más probable es: [yellow]{siguiente_mas_probable}[/yellow]",
                    title="[bold yellow]Predicción[/bold yellow]",
                    border_style="yellow"))

### FIN DEL PROGRAMA main.py
##
#
