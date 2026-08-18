"""
encriptador.py — Cifrado simétrico AES-256 con PyCryptodome
============================================================
BCY0010 · Fundamentos de Blockchain
EA1 · Act 1.1 · Encriptador simple y compraventa
IL1.1 · IL1.2

Descripción:
    Programa de línea de comandos que cifra y descifra archivos
    de texto plano (máximo 1 KB) utilizando AES-256 en modo CBC.

Uso:
    python encriptador.py cifrar <archivo.txt>
    python encriptador.py descifrar <archivo.enc>

Autor: <TU NOMBRE>
Fecha: <FECHA>
"""

from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

import os
import sys

TAMANIO_LLAVE = 32
TAMANIO_BLOQUE = AES.block_size
TAMANIO_MAX_ARCHIVO = 1024
ARCHIVO_LLAVE = "secret.key"


def generar_llave():
    """
    Genera una llave AES-256 criptográficamente segura y la guarda
    en un archivo. Si el archivo ya existe, carga la llave existente.
    """
    if os.path.exists(ARCHIVO_LLAVE):
        with open(ARCHIVO_LLAVE, "rb") as f:
            key = f.read()
        print("  Llave cargada desde 'secret.key'")
        return key
    else:
        key = get_random_bytes(TAMANIO_LLAVE)
        with open(ARCHIVO_LLAVE, "wb") as f:
            f.write(key)
        print("  Nueva llave generada y guardada")
        return key


def cifrar_archivo(ruta_archivo, key):
    """
    Cifra un archivo de texto plano usando AES-256 en modo CBC.
    """
    # Paso 1: Leer el archivo
    with open(ruta_archivo, "r", encoding="utf-8") as f:
        plaintext = f.read()

    # Paso 2: Validar tamaño
    if len(plaintext.encode("utf-8")) > TAMANIO_MAX_ARCHIVO:
        raise ValueError(f"El archivo excede el tamaño máximo de {TAMANIO_MAX_ARCHIVO} bytes (1 KB)")

    # Paso 3: Convertir a bytes
    plaintext_bytes = plaintext.encode("utf-8")

    # Paso 4: Crear el cifrador AES en modo CBC (IV automático)
    cipher = AES.new(key, AES.MODE_CBC)

    # Paso 5: Aplicar padding
    padded_data = pad(plaintext_bytes, TAMANIO_BLOQUE)

    # Paso 6: Cifrar
    cyphertext = cipher.encrypt(padded_data)

    if cipher is None or cyphertext is None:
        print("  ❌ No se pudo cifrar. Completa los TODO en cifrar_archivo().")
        return None, None

    # Paso 7: Obtener el IV y retornar
    iv = cipher.iv

    print(f"  Texto original:  {len(plaintext)} caracteres")
    print(f"  IV ({len(iv)} bytes):     {iv.hex()}")
    print(f"  Cyphertext:      {len(cyphertext)} bytes")
    print(f"  Cyphertext (hex): {cyphertext.hex()[:64]}...")

    return iv, cyphertext


def descifrar(iv, cyphertext, key):
    """
    Descifra un texto cifrado usando AES-256 en modo CBC.
    """
    # Paso 1: Crear descifrador
    cipher = AES.new(key, AES.MODE_CBC, iv=iv)

    # Paso 2: Descifrar
    padded_plaintext = cipher.decrypt(cyphertext)

    # Paso 3: Remover padding
    plaintext_bytes = unpad(padded_plaintext, TAMANIO_BLOQUE)

    # Paso 4: Decodificar a string
    plaintext = plaintext_bytes.decode("utf-8")

    if plaintext is None:
        print("  ❌ No se pudo descifrar. Completa los TODO en descifrar().")
        return None

    print(f"  Texto descifrado: {len(plaintext)} caracteres")

    return plaintext


def guardar_cifrado(archivo_salida, iv, cyphertext):
    """
    Guarda el IV y el cyphertext en un solo archivo binario.
    Formato: [IV (16 bytes)] + [cyphertext (N bytes)]
    """
    with open(archivo_salida, "wb") as f:
        f.write(iv + cyphertext)
    print(f"  Archivo cifrado guardado en: '{archivo_salida}'")


def cargar_cifrado(archivo_cifrado):
    """
    Lee un archivo cifrado y separa el IV del cyphertext.
    """
    with open(archivo_cifrado, "rb") as f:
        data = f.read()

    iv = data[:TAMANIO_BLOQUE]
    cyphertext = data[TAMANIO_BLOQUE:]

    print(f"  IV leído:        {iv.hex()}")
    print(f"  Cyphertext:      {len(cyphertext)} bytes")

    return iv, cyphertext


def main():
    if len(sys.argv) < 3:
        print("╔══════════════════════════════════════════════════════════╗")
        print("║  Encriptador AES-256 · BCY0010 · Act 1.1               ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print("║  Uso:                                                   ║")
        print("║    python encriptador.py cifrar   <archivo.txt>         ║")
        print("║    python encriptador.py descifrar <archivo.enc>        ║")
        print("╚══════════════════════════════════════════════════════════╝")
        sys.exit(1)

    accion = sys.argv[1].lower()
    archivo = sys.argv[2]

    if accion == "cifrar":
        print(f"\n🔒 Cifrando '{archivo}'...")
        print("─" * 40)

        key = generar_llave()
        if key is None:
            print("❌ Error: La función generar_llave() retornó None.")
            print("   Completa los TODO en la función generar_llave().")
            sys.exit(1)

        try:
            iv, cyphertext = cifrar_archivo(archivo, key)
        except Exception as e:
            print(f"❌ Error al cifrar: {e}")
            sys.exit(1)

        if cyphertext is None:
            print("❌ Error: La función cifrar_archivo() retornó None.")
            print("   Completa los TODO en la función cifrar_archivo().")
            sys.exit(1)

        archivo_salida = archivo + ".enc"
        guardar_cifrado(archivo_salida, iv, cyphertext)
        print("─" * 40)
        print("✅ Cifrado completado exitosamente.\n")

    elif accion == "descifrar":
        print(f"\n🔓 Descifrando '{archivo}'...")
        print("─" * 40)

        if not os.path.exists(ARCHIVO_LLAVE):
            print(f"❌ Error: No se encontró el archivo de llave '{ARCHIVO_LLAVE}'.")
            print("   Necesitas la misma llave usada para cifrar.")
            sys.exit(1)

        key = generar_llave()

        iv, cyphertext = cargar_cifrado(archivo)

        try:
            texto = descifrar(iv, cyphertext, key)
        except Exception as e:
            print(f"❌ Error al descifrar: {e}")
            sys.exit(1)

        if texto is None:
            print("❌ Error: La función descifrar() retornó None.")
            print("   Completa los TODO en la función descifrar().")
            sys.exit(1)

        archivo_salida = archivo.replace(".enc", ".dec.txt")
        with open(archivo_salida, "w", encoding="utf-8") as f:
            f.write(texto)
        print(f"  Archivo descifrado guardado en: '{archivo_salida}'")
        print("─" * 40)
        print("✅ Descifrado completado exitosamente.\n")

    else:
        print(f"❌ Acción '{accion}' no reconocida.")
        print("   Usa 'cifrar' o 'descifrar'.")
        sys.exit(1)


if __name__ == "__main__":
    main()