# Sistema de Entradas (Python)

Sistema por consola para gestionar entradas de un evento: registra un operador, permite registrar usuarios, cobrar entradas pendientes seleccionando a quién cobrar, y muestra un resumen completo con monto pagado, vuelto y hora de cobro. Incluye cupo limitado de 100 entradas por tipo (General, Estudiante, VIP).

## ✅ Funcionalidades

- Registro del **operador** al iniciar el programa.
- Menú interactivo con 4 opciones:
  1. Registrar usuario
  2. Cobrar una entrada pendiente (seleccionando usuario)
  3. Mostrar resumen
  4. Salir
- Registro de cada usuario con:
  - Nombre y apellido
  - Edad
  - Tipo de entrada (General / Estudiante / VIP)
  - Precio calculado (con descuento si corresponde)
  - Monto pagado, vuelto y hora del cobro (si se cobró)
  - Estado: **PENDIENTE** o **COBRADA**
- **Cupo de 100 entradas por tipo**:
  - El cupo se descuenta al registrar (se reserva la entrada).
- Validaciones robustas:
  - Texto no vacío
  - Edad entre 1 y 120
  - Opciones dentro de rango
  - Monto pagado positivo

## 🧾 Reglas del sistema

- Si el usuario tiene **menos de 16 años**, se **deniega el acceso** y no se registra.
- Precios base:
  - General: 5000
  - Estudiante: 3000
  - VIP: 9000
- Descuento:
  - Si edad >= 60 → 20% de descuento.
- Las entradas quedan como **PENDIENTES** hasta que se cobren desde la opción 2.

## 🛠️ Requisitos

- Python 3.x

No se necesitan librerías externas.

## ▶️ Cómo ejecutar

1. Guardá el código en un archivo, por ejemplo: `sistema_entradas.py`
2. Ejecutá desde la terminal:

```bash
python sistema_entradas.py
