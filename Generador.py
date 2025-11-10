import random
password="1234567890-=!@#$%^&*()_+~`qwertyuiop[]{}asdfghjklzxcvbnm,./<>?QWERTYUIOPASDFGHJKLZXCVBNM"
longitud=int(input("Ingresa la longitud de tu contraseña"))
contrasena=""
for i in range(longitud):
    contrasena += random.choice(password)
print("Esta es tu contraseña:", contrasena)
