# Registro de usuario
  # Valida nombre, edad, correo y acumula los errores en una lista

def validar_datos(nombre, edad, correo):

    errores = []

    try:
        # Validar nombre
        if not isinstance(nombre, str):
            errores.append("El nombre debe ser texto")

        if nombre.strip() == "":
            errores.append("El nombre no puede estar vacío")

        if nombre.isdigit():
            errores.append("El nombre no puede ser solo números")

        # Validar edad
        try:
            edad_convertida = int(edad)
            if edad_convertida <= 0:
                errores.append("La edad debe ser mayor que cero")
        except ValueError:
            errores.append("La edad debe ser un número entero válido")

        # Validar correo
        if "@" and ".com" not in correo:
            errores.append("El correo debe contener '@' y '.com' ")

        # Ejemplo tercera excepción real
        if edad == "1":
            try:
                prueba = 10 / 0
            except ZeroDivisionError:
                errores.append("Error interno de división detectado (ZeroDivisionError).")

    except TypeError:
        errores.append("Error de tipo detectado")

    finally:
        print("\nFinalizó proceso de validación")

    # Mostrar resultados
    if errores:
        print("\nSe encontraron los siguientes errores:")
        for error in errores:
            print(" -", error)
    else:
        print("\nUsuario registrado correctamente")


# Función para pedir datos

def registrar_usuario():
    print("=== REGISTRO DE USUARIO ===")

    nombre = input("Ingrese su nombre: ")
    edad = input("Ingrese su edad: ")
    correo = input("Ingrese su correo electrónico: ")

    validar_datos(nombre, edad, correo)


# Ejecución

if __name__ == "__main__":
    registrar_usuario()