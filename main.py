# Sistema de entradas con operador + registro de usuarios + cobro seleccionable
# + resumen con vuelto y hora + cupo de 100 entradas por tipo (General/Estudiante/VIP)

from datetime import datetime


# -------------------------
# Helpers de validación
# -------------------------
def pedir_texto_no_vacio(mensaje):
    texto = input(mensaje).strip()
    while texto == "":
        print("⚠️  No puede estar vacío.")
        texto = input(mensaje).strip()
    return texto


def pedir_entero_en_rango(mensaje, minimo, maximo):
    while True:
        try:
            n = int(input(mensaje))
            if n < minimo or n > maximo:
                print(f"⚠️  Número inválido. Debe estar entre {minimo} y {maximo}.")
            else:
                return n
        except ValueError:
            print("⚠️  Ingrese un número entero válido.")


def pedir_monto_positivo(mensaje):
    while True:
        try:
            monto = float(input(mensaje))
            if monto <= 0:
                print("⚠️  El monto debe ser mayor a 0.")
            else:
                return monto
        except ValueError:
            print("⚠️  Ingrese un número válido (ej: 5000 o 5000.50).")


# -------------------------
# Menú y entradas
# -------------------------
def mostrar_menu():
    print("\n" + "=" * 50)
    print("1 - Registrar usuario")
    print("2 - Cobrar una entrada pendiente (elegir usuario)")
    print("3 - Mostrar resumen")
    print("4 - Salir")
    print("=" * 50)


def pedir_tipo_entrada():
    print("\nTipos de entrada:")
    print("1 - General")
    print("2 - Estudiante")
    print("3 - VIP")
    return pedir_entero_en_rango("Seleccione tipo (1-3): ", 1, 3)


def nombre_tipo_entrada(tipo):
    if tipo == 1:
        return "General"
    elif tipo == 2:
        return "Estudiante"
    else:
        return "VIP"


def calcular_precio(tipo, edad):
    # Precios base
    if tipo == 1:
        precio = 5000
    elif tipo == 2:
        precio = 3000
    else:
        precio = 9000

    # Descuento >= 60
    if edad >= 60:
        precio = precio * 0.8

    return float(precio)


def cobrar_entrada(precio):
    print(f"\nTotal a pagar: {precio:.2f}")
    monto_pagado = pedir_monto_positivo("Ingrese el monto pagado: ")

    if monto_pagado >= precio:
        vuelto = monto_pagado - precio
        print(f"✅ Cobro exitoso. Vuelto: {vuelto:.2f}")
        return True, float(monto_pagado), float(vuelto)
    else:
        faltan = precio - monto_pagado
        print(f"❌ Dinero insuficiente. Faltan: {faltan:.2f}")
        return False, float(monto_pagado), 0.0


# -------------------------
# Pendientes y resumen
# -------------------------
def mostrar_cupos(cupos):
    print("\nCUPOS DISPONIBLES:")
    print(f"General: {cupos['General']}")
    print(f"Estudiante: {cupos['Estudiante']}")
    print(f"VIP: {cupos['VIP']}")


def listar_pendientes(usuarios):
    # Devuelve lista de índices (posiciones en usuarios) que están pendientes
    pendientes = []
    for i, u in enumerate(usuarios):
        if not u["cobrado"]:
            pendientes.append(i)
    return pendientes


def mostrar_pendientes(usuarios, pendientes):
    print("\nENTRADAS PENDIENTES:")
    print("-" * 60)
    for pos, idx in enumerate(pendientes, start=1):
        u = usuarios[idx]
        print(
            f"{pos}) {u['nombre']} {u['apellido']} | Edad: {u['edad']} | "
            f"Entrada: {u['entrada']} | Precio: {u['precio']:.2f}"
        )
    print("-" * 60)


def mostrar_resumen(operador, usuarios, recaudacion_total, entradas_cobradas, cupos):
    print("\n" + "#" * 60)
    print("RESUMEN DEL SISTEMA")
    print("#" * 60)
    print(f"Operador: {operador}")
    print(f"Usuarios registrados: {len(usuarios)}")
    print(f"Entradas cobradas: {entradas_cobradas}")
    print(f"Recaudación total: {recaudacion_total:.2f}")

    mostrar_cupos(cupos)

    if len(usuarios) == 0:
        print("\n(No hay usuarios registrados aún.)")
        return

    print("\nDETALLE DE USUARIOS:")
    for i, u in enumerate(usuarios, start=1):
        estado = "COBRADA" if u["cobrado"] else "PENDIENTE"
        hora = u["hora_cobro"] if u["hora_cobro"] != "" else "-"
        print("-" * 60)
        print(f"{i}) {u['nombre']} {u['apellido']}")
        print(f"   Edad: {u['edad']}")
        print(f"   Entrada: {u['entrada']} | Precio: {u['precio']:.2f}")
        print(f"   Monto pagado: {u['monto_pagado']:.2f}")
        print(f"   Vuelto: {u['vuelto']:.2f}")
        print(f"   Hora de cobro: {hora}")
        print(f"   Estado: {estado}")
    print("-" * 60)


# -------------------------
# Programa principal
# -------------------------
def main():
    print("=== Sistema de Entradas ===")
    operador = pedir_texto_no_vacio("Ingrese el nombre del operador: ")

    # Cupo: 100 por tipo
    cupos = {
        "General": 100,
        "Estudiante": 100,
        "VIP": 100
    }

    usuarios = []

    recaudacion_total = 0.0
    entradas_cobradas = 0

    while True:
        mostrar_menu()
        opcion = pedir_entero_en_rango("Elegí una opción (1-4): ", 1, 4)

        # -------------------------
        # Opción 1: Registrar usuario
        # -------------------------
        if opcion == 1:
            mostrar_cupos(cupos)

            nombre = pedir_texto_no_vacio("Nombre: ")
            apellido = pedir_texto_no_vacio("Apellido: ")
            edad = pedir_entero_en_rango("Edad (1-120): ", 1, 120)

            if edad < 16:
                print("⛔ Acceso denegado: menor de 16 años. No se registra.")
                continue

            tipo = pedir_tipo_entrada()
            entrada = nombre_tipo_entrada(tipo)

            # Validar cupo por tipo
            if cupos[entrada] <= 0:
                print(f"⛔ No hay cupos disponibles para {entrada}.")
                continue

            precio = calcular_precio(tipo, edad)

            registro = {
                "nombre": nombre,
                "apellido": apellido,
                "edad": edad,
                "entrada": entrada,
                "precio": precio,
                "monto_pagado": 0.0,
                "vuelto": 0.0,
                "hora_cobro": "",
                "cobrado": False
            }

            usuarios.append(registro)
            cupos[entrada] -= 1  # reservamos el cupo al registrar (queda pendiente de cobro)

            print(f"✅ Usuario registrado. Entrada: {entrada}. Total a pagar: {precio:.2f}")
            print("ℹ️  La entrada quedó PENDIENTE. Andá a opción 2 para cobrar.")

        # -------------------------
        # Opción 2: Cobrar pendiente (elegir usuario)
        # -------------------------
        elif opcion == 2:
            pendientes = listar_pendientes(usuarios)

            if len(pendientes) == 0:
                print("⚠️  No hay entradas pendientes para cobrar.")
                continue

            mostrar_pendientes(usuarios, pendientes)
            elegir = pedir_entero_en_rango(
                f"Elegí cuál cobrar (1-{len(pendientes)}): ", 1, len(pendientes)
            )

            idx_usuario = pendientes[elegir - 1]
            u = usuarios[idx_usuario]

            ok, monto_pagado, vuelto = cobrar_entrada(u["precio"])

            # Guardamos intento (como pediste: monto pagado siempre queda registrado)
            u["monto_pagado"] = monto_pagado
            u["vuelto"] = vuelto

            if ok:
                u["cobrado"] = True
                u["hora_cobro"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                recaudacion_total += u["precio"]
                entradas_cobradas += 1

            else:
                print("ℹ️  Sigue PENDIENTE. Podés volver a intentar cobrarlo (opción 2).")

        # -------------------------
        # Opción 3: Resumen
        # -------------------------
        elif opcion == 3:
            mostrar_resumen(operador, usuarios, recaudacion_total, entradas_cobradas, cupos)

        # -------------------------
        # Opción 4: Salir
        # -------------------------
        else:
            print("\nGracias por usar el sistema.")
            print(f"Operador: {operador}")
            print(f"Recaudación total final: {recaudacion_total:.2f}")
            mostrar_cupos(cupos)
            break


if __name__ == "__main__":
    main()