import time
import json
import os

# ---------------------------------------------------------
# DICCIONARIO DE SIMBOLOGÍA TÉCNICA (ASCII ART)
# ---------------------------------------------------------
SIMBOLOS = {
    "inicio_fin": "   (  INICIO / FIN  )   ",
    "entrada_salida": "    /--------------/   \n   /  DATOS E/S   /    \n  /--------------/     ",
    "proceso": "  +--------------+     \n  |  ASIGNACIÓN  |     \n  +--------------+     ",
    "decision": "      /  \\            \n     < SI/NO >         \n      \\  /            ",
    "subproceso": "   <-------------->    \n  /  SUB-ALTERNA   \\   \n   <-------------->    ",
    "repetitivo": "   Hexágono: [OPERACIÓN REPETITIVA]   ",
    "reporte": "  +--------------+     \n  |   REPORTE    |     \n  |   IMPRESO    |     \n  +----------~~~~      ",
    "disco": "   .-----------.       \n  (  DISCO MAG. )      \n   '-----------'       "
}

# ---------------------------------------------------------
# DATOS DEL SISTEMA
# ---------------------------------------------------------
INVENTARIO = {
    "manzanas": 1500, "arroz": 3500, "leche": 4000, "huevos": 18000, "pan": 3000,
    "pasta": 2800, "cereal": 12000, "cafe": 8500, "chocolate": 5500, "sal": 1200,
    "azucar": 3800, "aceite": 9500, "frijoles": 6000, "lentejas": 4500, "detergente": 15000
}

IVA = 0.19
ARCHIVO_REGISTRO = "registro_pedidos.json"

# ---------------------------------------------------------
# FUNCIONES DE SOPORTE LÓGICO
# ---------------------------------------------------------
def mostrar_paso(tipo_simbolo, descripcion):
    """Muestra el paso del proceso con su respectivo símbolo ASCII."""
    print(f"\n--- EJECUTANDO PASO: {descripcion} ---")
    print(SIMBOLOS.get(tipo_simbolo, ""))

def calcular_precio_final(precio_base):
    """Realiza el cálculo del valor comercial con IVA."""
    return precio_base * (1 + IVA)

def obtener_input_entero(mensaje):
    """Solicita un número entero y valida la entrada."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("❌ Entrada inválida. Se requiere un número entero.")

def guardar_registro(nombre_usuario, carrito, total):
    """Guarda la orden en un archivo JSON sin sobrescribir registros previos."""
    nuevo_registro = {
        "fecha": time.strftime("%Y-%m-%d %H:%M:%S"),
        "cliente": nombre_usuario,
        "monto_total": total,
        "items_comprados": len(carrito)
    }

    registros = []
    if os.path.exists(ARCHIVO_REGISTRO):
        try:
            with open(ARCHIVO_REGISTRO, "r") as f:
                registros = json.load(f)
                if not isinstance(registros, list):
                    registros = [registros]
        except (json.JSONDecodeError, IOError):
            registros = []

    registros.append(nuevo_registro)

    with open(ARCHIVO_REGISTRO, "w") as f:
        json.dump(registros, f, indent=4)
    print("\n💾 Orden respaldada en el sistema institucional.")

# ---------------------------------------------------------
# FLUJO PRINCIPAL (ALGORITMO)
# ---------------------------------------------------------
def main():
    mostrar_paso("inicio_fin", "Inicio del sistema de atención")

    mostrar_paso("entrada_salida", "Identificación del Usuario")
    nombre_usuario = input("Por favor, ingrese su nombre para iniciar la orden: ").strip()
    if not nombre_usuario:
        nombre_usuario = "Invitado"

    print(f"\nBienvenido/a, {nombre_usuario}. Iniciando sesión en el portal...")
    time.sleep(0.5)

    mostrar_paso("entrada_salida", "Consulta de lista de productos")
    desea_ver = input(f"{nombre_usuario}, ¿desea visualizar nuestra lista de precios? (S/N): ").upper()
    
    if desea_ver == "S":
        print("\n" + "="*40)
        print("   CATÁLOGO DISPONIBLE   ")
        print("="*40)
        for prod, precio in INVENTARIO.items():
            print(f"• {prod.capitalize():<12} | Precio base: ${precio:>6}")
        print("="*40)

    cantidad_articulos = obtener_input_entero(f"\n{nombre_usuario}, ¿cuántos artículos diferentes desea añadir?: ")
    
    carrito = []
    total_acumulado = 0.0

    for i in range(cantidad_articulos):
        print(f"\n--- Selección de artículo {i+1} de {cantidad_articulos} ---")
        mostrar_paso("repetitivo", "Selección de producto")
        
        eleccion = input("Escriba el nombre del producto: ").lower().strip()

        mostrar_paso("decision", "Validación de stock")
        if eleccion in INVENTARIO:
            mostrar_paso("subproceso", "Cálculo de IVA")
            precio_neto = calcular_precio_final(INVENTARIO[eleccion])
            
            carrito.append({"nombre": eleccion, "precio": precio_neto})
            total_acumulado += precio_neto
            print(f"✅ Añadido: {eleccion.capitalize()} | Precio final: ${precio_neto:.2f}")
        else:
            print(f"⚠️ El producto '{eleccion}' no está disponible.")
            if input("¿Desea buscar un sustituto? (S/N): ").upper() == "S":
                print("Buscando en base de datos secundaria... (Simulado)")

    mostrar_paso("reporte", "Generación de factura")
    print("\n" + "*"*45)
    print(f"RESUMEN DE COMPRA - CLIENTE: {nombre_usuario.upper()}")
    print("*"*45)
    
    if carrito:
        for item in carrito:
            print(f"• {item['nombre'].capitalize():<15} | Subtotal: ${item['precio']:>10.2f}")
        print("-" * 45)
        print(f"TOTAL FINAL A PAGAR: ${total_acumulado:.2f}")
        
        mostrar_paso("disco", "Registro en memoria")
        guardar_registro(nombre_usuario, carrito, total_acumulado)
    else:
        print("No se realizaron compras.")

    print("*"*45)
    mostrar_paso("inicio_fin", "Cierre del proceso lógico")

if __name__ == "__main__":
    main()
