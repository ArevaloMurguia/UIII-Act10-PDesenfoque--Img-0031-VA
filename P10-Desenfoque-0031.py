# ============================================================
# UIII ACT 10 - DESENFOQUE CON OPENCV
# Alumno: Arevalo Rafael
# Numero de control: 0031
# Actividad: Filtros espaciales y suavizado de imagenes
# ============================================================

import cv2
import numpy as np
import sys

# ============================================================
# 0. CARGAR IMAGEN ORIGINAL
# ============================================================

print("Cargando imagen original...")

img = cv2.imread("Original.jpg")

if img is None:
    print("Error: No se encontro original.jpg")
    sys.exit()

cv2.imshow("0. Imagen Original - Leonardo da Vinci", img)
print("Presiona una tecla para continuar...")
cv2.waitKey(0)

# ============================================================
# 1. DESENFOQUE GAUSSIANO
# ============================================================

print("1. Aplicando desenfoque Gaussiano...")

gauss_img = cv2.GaussianBlur(img, (15, 15), 0)

cv2.imshow("1. Desenfoque Gaussiano", gauss_img)
cv2.imwrite("1_desenfoque_gaussiano.jpg", gauss_img)

print("Imagen guardada.")
cv2.waitKey(0)

# ============================================================
# 2. CONVOLUCION PERSONALIZADA
# ============================================================

print("2. Aplicando convolucion...")

kernel = np.ones((9, 9), np.float32) / 81

conv_img = cv2.filter2D(img, -1, kernel)

cv2.imshow("2. Convolucion 9x9", conv_img)
cv2.imwrite("2_convolucion.jpg", conv_img)

print("Imagen guardada.")
cv2.waitKey(0)

# ============================================================
# 3. DESENFOQUE DE CAJA
# ============================================================

print("3. Aplicando desenfoque de caja...")

box_img = cv2.blur(img, (15, 15))

cv2.imshow("3. Desenfoque de Caja", box_img)
cv2.imwrite("3_desenfoque_caja.jpg", box_img)

print("Imagen guardada.")
cv2.waitKey(0)

# ============================================================
# 4. DESENFOQUE DE MEDIANA
# ============================================================

print("4. Aplicando desenfoque de mediana...")

median_img = cv2.medianBlur(img, 15)

cv2.imshow("4. Desenfoque de Mediana", median_img)
cv2.imwrite("4_desenfoque_mediana.jpg", median_img)

print("Imagen guardada.")
cv2.waitKey(0)

# ============================================================
# CIERRE DEL PROGRAMA
# ============================================================

cv2.destroyAllWindows()

print("====================================")
print("PRACTICA COMPLETADA CORRECTAMENTE")
print("Se generaron los cuatro resultados.")
print("=================Arevalo Rafael NC:0031===================")
