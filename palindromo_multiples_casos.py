#palindromo o no?
#varios posibles casos
#palindromo palabra invertida al derecho y reves

#ej oso menem radar

#  [::-1] esto devuelve la palabra al reves
"""
def es_palindromo(palabra):
    palabra= palabra.lower()
    return palabra == palabra[::-1]

print(es_palindromo('Radar'))

"""


"""


def es_alindromo(str):
     #eliminamos los espacios
    s = ' '.join(str.split())
    #conv a minuscula
    s = s.lower()
    #eliminamos los caract no alfanum o tildes
    s = ' '.join(c for c in s if.isalnum())
    #comparamos con su reverso
    return s == s[::-1]
    
 ___________explicacion
 
 def es_palindromo(texto):
    # Definimos una función llamada es_palindromo
    # Recibe un parámetro llamado 'texto', que debe ser una cadena (string)

    s = ' '.join(texto.split())
    # texto.split():
    #   Divide el texto en una lista de palabras, eliminando espacios extra
    # ' '.join(...):
    #   Vuelve a unir las palabras con un solo espacio
    # ¿Por qué?
    #   Para normalizar los espacios y evitar errores al comparar

    s = s.lower()
    # Convierte todo el texto a minúsculas
    # ¿Por qué?
    #   Para que la comparación no falle por mayúsculas o minúsculas

    s = ''.join(c for c in s if c.isalnum())
    # Recorremos cada carácter 'c' del texto
    # c.isalnum(): (elimina caract no validos)
    #   Devuelve True si el carácter es letra o número
    # ¿Por qué?
    #   Eliminamos espacios, tildes, signos y puntuación
    # ''.join(...):
    #   Unimos los caracteres válidos en una sola cadena

    return s == s[::-1]
    # s[::-1]:
    #   Invierte la cadena
    # Comparamos el texto original con el invertido
    # Si son iguales → es palíndromo (True)
    # Si no → False

 

"""
"""
palabra = input('Introduce la palabra que crees es palindroma ,')
palabra = palabra.lower()
palabra = palabra.replace(' ', '')
 
if palabra== palabra[::-1]:
    print('Correcto, es palindromo')
else:
    print('Incorrecto, no es palindromo')

"""


texto = input('Palabra: ,')
invertido = ''

"""
    # Colocamos el carácter actual delante de la cadena 'invertido'
    # ¿Por qué?
    #   Al poner cada letra delante, se va formando el texto al revés
    # Ejemplo:
    #   texto = "oso"
    #   vuelta 1: 'o' + ''   → 'o'
    #   vuelta 2: 's' + 'o'  → 'so'
    #   vuelta 3: 'o' + 'so' → 'oso'

if texto == invertido:
    # Comparamos el texto original con el texto invertido
    # Si son exactamente iguales, la palabra se lee igual al revés


"""




for caracter in texto:
    invertido= caracter+ invertido
    
if texto == invertido:
    print('Correcto, es palindromo')
else:
    print('Incorrecto, no es palindromo')
    
    
    
    
    


















