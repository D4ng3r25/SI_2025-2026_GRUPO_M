import base64

def encode_base64(text):
    #Codifica el texto normal a Base64
    text_bytes = text.encode('utf-8')
    #Realiza la codificación a base64
    base64_bytes = base64.b64encode(text_bytes)
    #Lo devuelve como un string de texto normal
    return base64_bytes.decode('utf-8')

def decode_base64(encoded_text):
    #Decodifica texto en Base64 a texto normal
    base64_bytes = encoded_text.encode('utf-8')
    #Realiza la decodificación
    text_bytes = base64.b64decode(base64_bytes)
    #Lo devuelve como un string normal
    return text_bytes.decode('utf-8')


#Decodificar
base64_input = "VVJKQ3tTTTRMTF9CNFMzXzY0fQ=="
decoded_text = decode_base64(base64_input)
print(f"Texto decodificado: {decoded_text}")

#Codificar
texto_prueba = "URJC{SM4LL_B4S3_64}"
encoded_text = encode_base64(texto_prueba)
print(f"Texto codificado de nuevo: {encoded_text}")