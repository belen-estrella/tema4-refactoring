# ============================================================
# Programa: Gestión de notas de alumnos
# Descripción: Calcula la media de tres notas por alumno
#              y muestra su calificación correspondiente.
# Autora: Belén Estrella González
# Fecha: 25/02/2026
# ============================================================

def calcular_media(nota1, nota2, nota3):
    """
    Calcula la media aritmética de tres notas.
    Args:
        nota1 (float): Primera nota del alumno.
        nota2 (float): Segunda nota del alumno.
        nota3 (float): Tercera nota del alumno.
    Returns:
        float: La media de las tres notas (valor entre 0 y 10).
    """
    return (nota1 + nota2 + nota3) / 3

def obtener_calificacion(media):
    """
    Devuelve la calificación textual según la media obtenida.
    Args:
        media (float): Media aritmética de las notas del alumno.
    Returns:
        str: Calificación textual (Sobresaliente, Notable, Aprobado o Suspenso).
    """
    if media >= 9:
        return "Sobresaliente"
    elif media >= 7:
        return "Notable"
    elif media >= 5:
        return "Aprobado"
    else:
        return "Suspenso"

def esta_aprobado(media):
    """
    Comprueba si el alumno ha aprobado según su media.
    Args:
        media (float): Media aritmética de las notas del alumno.
    Returns:
        bool: True si la media es mayor o igual a 5, False en caso contrario.
    """
    if media >= 5:  # El aprobado mínimo es 5
        print("aprobado")
        return True
    else:
        print("suspendido")
        return False

def mostrar_resultado(nombre, nota1, nota2, nota3):
    """
    Muestra por pantalla el nombre, las notas, la media y la calificación de un alumno.
    Args:
        nombre (str): Nombre completo del alumno.
        nota1 (float): Primera nota del alumno.
        nota2 (float): Segunda nota del alumno.
        nota3 (float): Tercera nota del alumno.
    """
    print("Alumno: " + nombre)
    print("Nota 1: " + str(nota1))
    print("Nota 2: " + str(nota2))
    print("Nota 3: " + str(nota3))
    media = calcular_media(nota1, nota2, nota3)  # Se reutiliza la función para evitar duplicar código
    print("Media: " + str(media))
    print(obtener_calificacion(media))
    print("----------------------")

def main():
    """
    Función principal que ejecuta el programa con los datos de los alumnos.
    """
    mostrar_resultado("Ana García", 8, 7, 9)
    mostrar_resultado("Luis Pérez", 4, 5, 3)
    mostrar_resultado("Marta Gómez", 6, 7, 5)

main()