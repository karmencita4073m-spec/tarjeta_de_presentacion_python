#Colores
NEGRO = "\033[30m"
ROJO ="\033[31m"
VERDE = "\033[32m"
AMARILLO = "\033[33m"
AZUL= "\033[34m"
MAGENTA = "\033[35m"
CIAN = "\033[36m"
BLANCO = "\033[37m"
GRISCLARO  = "\033[38;5;208m"
ROJOCLARO = "\033[91m"
VERDECLARO = "\033[92m"
AMARILLOCLARO = "\033[93m"
AZULCLARO  = "\033[94m"
CIANCLARO = "\033[95m"
BLANCOBRILLANTE = "\033[96m"
MORADO = "\033[95m"
PLATA = "\033[97m"
NEGRITA = "\033[1m"
RESET = "\033[0m"

#divisor
ANCHO = 50

#BORDES
borde_horizontal = AMARILLO + NEGRITA + "-" * ANCHO + RESET
borde_vertical = AMARILLO + PLATA + "|" + RESET
divisor = ROJO + NEGRITA + "+" + "-" * ANCHO +  "+"  + RESET

#Pidiendo los datos
nombre_completo = input("Dime  cual es tu nombre completo:"). strip().title()
felicitacion = input("que deseas hoy:").strip()
frase = input("Una frase que te guste o identifique:").strip()

#Salida de datos
print("\n"+ borde_horizontal)
print(borde_vertical + " " * (ANCHO -2) + borde_vertical)
print(borde_vertical + AMARILLO + NEGRITA + f"{nombre_completo:^{ANCHO -3}}" + RESET + borde_vertical)
print(borde_vertical + AMARILLO + NEGRITA + f"{felicitacion:^{ANCHO -3}}" + RESET +  borde_vertical)
print(borde_vertical + " " * (ANCHO -2) + borde_vertical)
print(divisor)
print(borde_vertical + AMARILLO + NEGRITA + f"{frase:^{ANCHO -2}}" + RESET + borde_vertical)
print(borde_vertical + " "  * (ANCHO-2) + borde_vertical)
print(borde_horizontal)
