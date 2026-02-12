import secrets
import string

def generar_contraseña(longitud=16):
    if longitud < 4:
        raise ValueError("La longitud mínima recomendada es 4")

    caracteres = string.ascii_letters + string.digits + string.punctuation

    contraseña = [
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.digits),
        secrets.choice(string.punctuation)
    ]

    while len(contraseña) < longitud:
        contraseña.append(secrets.choice(caracteres))

    secrets.SystemRandom().shuffle(contraseña)

    return ''.join(contraseña)


print("🔐 Generador de Contraseñas Seguras")
longitud = int(input("Longitud deseada (ej: 16): "))
    
pwd = generar_contraseña(longitud)
print("\nContraseña generada:")
print(pwd)
