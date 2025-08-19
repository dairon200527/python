def generador_primos():
    """Genera números primos indefinidamente"""
    
    def es_primo(n):   #numeros primos
        if n < 2:#
            return False    
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False
        return True
    
    num = 2
    while True:   # si si es primo  empieza este ciclo
        if es_primo(num):
            yield num 
        num += 1  # 

# Ejemplo de uso
primos = generador_primos()

print("Los primeros 10 números primos:")
for _ in range(10): #lo repite 10 veces
    print(next(primos)) #genera el siguiente primo

print("\nSiguientes 5 números primos:") #e,pieza desde donde se quedo 
for _ in range(5): #imprime los siguientes 5 numeros
    print(next(primos))
