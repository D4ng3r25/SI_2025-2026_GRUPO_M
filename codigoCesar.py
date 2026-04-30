ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def cesar_cipher(text, shift):
    """
    Codificador y decodificador César.
    Para codificar, usa el desplazamiento original.
    Para decodificar, usa el desplazamiento inverso.
    """
    result = ""
    text = text.upper()

    for char in text:
        if char in ALPHABET:
            # Encontrar la posición actual de la letra
            index = ALPHABET.index(char)
            # Calcular la nueva posición con el desplazamiento
            new_index = (index + shift) % len(ALPHABET)
            result += ALPHABET[new_index]
        else:
            # Si no es una letra (números, guiones bajos), se deja igual
            result += char

    return result

# texto cifrado
cipher_text = "ROGZZ3P4O_Q1J3"

# descifrado
# sabemos (por dcode.fr) que el texto se cifró con un desplazamiento 
# de +23 (que es igual a -3). Para revertirlo, aplicamos un desplazamiento de +3.
decryption_shift = 3
decoded_text = cesar_cipher(cipher_text, decryption_shift)
print(f"Texto descifrado: {decoded_text}")

# codificado
# Si quisieramos volver a cifrar URJCC3S4R_T1M3, se tendría que usar el desplazamiento original (23 o -3)
encryption_shift = 23
encoded_text = cesar_cipher(decoded_text, encryption_shift)
print(f"Texto vuelto a cifrar: {encoded_text}")