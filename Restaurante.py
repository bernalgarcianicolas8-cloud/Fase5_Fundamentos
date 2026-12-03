def Calcular_Precio(Categoria_Producto, Precio_Base):
    if Categoria_Producto == Categoria and Precio_Base > Umbral:
        return Precio_Base - (Precio_Base * Descuento)
    else:
        return Precio_Base

Menu = [
    ["Sopa", "Entrada", 10000],
    ["Empanadas", "Entrada", 12000],
    ["Patacones con Queso", "Entrada", 14000],
    ["Nachos con Guacamole", "Entrada", 18000],
    ["Palitos de Queso", "Entrada", 13000],
    ["Arepa con Queso", "Entrada", 7000],
    ["Arroz con Pollo", "Plato Fuerte", 15000],
    ["Pechuga a la Plancha", "Plato Fuerte", 25000],
    ["Gaseosa 1.5L", "Bebidas", 6000],
    ["Limonada de Coco", "Bebidas", 12000],
    ["Pudin de Chocolate", "Postres", 8000],
    ["Brownie con Helado", "Postres", 14000],
    ["Salchipapa Mini", "Menu Infantil", 10000],
    ["Hamburguesa", "Comida Rapida", 12000],
    ["Pizza Personal", "Comida Rapida", 20000]
]

#Muestra el Menu
print("             Menu              ")
for i in range(len(Menu)):
    print(f"{i+1} - {Menu[i]}")
    
# Definimos la Condicion
Categoria = "Entrada"
Umbral = 10000
Descuento = 0.15

# Aplicamos el descuento segun corresponda

for i in range(len(Menu)):
    nuevo_precio = Calcular_Precio(Menu[i][1], Menu[i][2])

    if nuevo_precio < Menu[i][2]:
        print(f"\nEl plato: {Menu[i][0]} tiene un descuento del 15%")
        print(f"El precio original: {Menu[i][2]}")
        print(f"El precio con descuento: {nuevo_precio}")
    else:
        print(f"\nEl plato: {Menu[i][0]} no tiene descuento")
        print(f"El precio original: {Menu[i][2]}")
        print(f"El precio final: {nuevo_precio}")