from matrices_lib import Matriz
from sympy import sympify
from random import randint

# =============================================================================
# EJEMPLOS DE USO
# =============================================================================
class demostracion():
    def __init__(self):
        print("=" * 60)
        print("🎪 DEMOSTRACIÓN CLASE matriz")
        print("=" * 60)
        
        # Ejemplo 1: Matrices numéricas
        print("\n" + "🔢 MATRICES NUMÉRICAS".center(60))
        
        self.A = Matriz("[1, 2, 3] [4, 5, 6]")
        
        self.B = Matriz("[8, 9, 10][11, 12, 13]") 
        
        self.C = Matriz("[1,2,3][0,5,6][0,0,9]")
        #[1,2,3]
        #[0,5,6]
        #[0,0,9]
        self.D = Matriz("[5,3,11,-3][8,7,4,0][12,-7,5,9]")

        # Sistema a resolver:
        # x + y + 2z = 9
        # 2x + 4y - 3z = 1
        # 3x + 6y - 5z = 0
        # Solución esperada: x=1, y=2, z=3

        self.E = Matriz("[1, 1, 2, 9][2, 4, -3, 1][3, 6, -5, 0]")

        self.V1 = Matriz("[1, 2, 3]")
        self.V2 = Matriz("[4, 5, 6]")

        self.F = Matriz("['a', 'b']['c', 'd']")
        self.G = Matriz("['x', 'y']['z', 'w']")
    
    def matrices(self):

        try:
            print(f"\n 🎯 OPERACIÓNES DE SUMA: A + B")

            self.A.display("Matriz A")
            self.B.display("Matriz B")
            resultado = self.A + self.B
            resultado.display("Resultado A + B")

        except (ValueError, TypeError) as e:
            print(e)
            

        try:
            print(f"\n 🎯 OPERACIÓNES DE SUMA: A + (-B)")
            self.A.display("Matriz A")
            self.B.display("Matriz B")
            inverso_aditivo = -self.B
            inverso_aditivo.display("Matriz -B (inverso aditivo de B)")
            resultado = self.A + inverso_aditivo
            resultado.display("Resultado A + (-B)")
        except (ValueError, TypeError) as e:
            print(e)

        try:
            print("\n 🎯  PRODUCTO POR ESCALAR: 3 * A")
            self.A.display("Matriz A")

            escalar = 3
            resultado = self.A.mult_escalar(escalar)
            resultado.display(f"Resultado {escalar} * A")
        except (ValueError, TypeError) as e:
            print(f"✅ Error capturado correctamente: {e}")

        try:
            print(f"\n 🎯 PRODUCTO PUNTO:(V1 · V2)")

            self.V1.display("Vector V1")
            self.V2.display("Vector V2")

            pasos, resultado = self.V1.producto_punto(self.V2) # Capturar ambos valores
            
            print(f"Cálculo: {' + '.join(pasos)} = {resultado}")
            print(f"📐 Resultado del producto punto: {resultado}")
                
        except (ValueError, TypeError) as e:
            print(e)


        try:
            print(f"\n 🎯  MULTIPLICACION: A * C")
            self.A.display("Matriz A")
            self.B.display("Matriz B")
            resultado = self.A * self.C
            resultado.display("Resultado A * C")
        except (ValueError, TypeError) as e:
            print(e)

        try:
            print("\n  OPERACIONES ELEMENTALES : SUMA DE RENGLON en D R2 += R3")

            self.D.display("Matriz D")
    
            r1=2
            r2=3
            
            resultado = self.D.suma_entre_renglones(r1=r1, r2=r2)
            resultado.display("Resultado en D: R{r1} += R{r2}")
        except (ValueError, TypeError) as e:
            print(f"✅ Error capturado correctamente: {e}")
    

        try:
            # Operación de multiplicar renglón por escalar
            print(f"\n🎯 OPERACIONES ELEMENTALES: PRODUCTO DE UN RENGLON en D R1 = 3*R1")
            self.D.display("Matriz D")

            escalar = 3
            renglon = 1 
            resultado = self.D.multiplicar_renglon_por_escalar(r=renglon, escalar=escalar)
            resultado.display("Resultado de D: R{renglon} = {escalar}*R{renglon}}")

        except (ValueError, TypeError) as e:
            print(f"✅ Error capturado correctamente: {e}")


        # Ejemplo 3: Matrices con símbolos
        print("\n 🔣 MATRICES CON SÍMBOLOS".center(60))
        
        
        try:
            # --- ¿Qué operaciones se pueden aplicar a matrices simbólicas? ---
            #
            # Las operaciones algebraicas fundamentales (suma, resta, multiplicación, determinante, inversa)
            # SÍ se pueden aplicar. Sympy las maneja de forma abstracta, devolviendo una nueva
            # expresión simbólica como resultado.
            #
            # Lo que NO se puede hacer es obtener un resultado numérico final, a menos que
            # se sustituyan los símbolos por valores concretos.
            
            print("\n--- Operaciones simbólicas válidas ---")
            
            self.F.display("Matriz simbólica F")
            self.G.display("Matriz simbólica G")
            
            (self.F + self.G).display("Suma simbólica (F + G)")
            (self.F * self.G).display("Multiplicación simbólica (F * G)")
            
        except (ValueError, TypeError) as e:
            print(e)
        
        # Ejemplo 5: Operaciones inválidas
        print("\n" + "🚫 OPERACIONES INVÁLIDAS".center(60))
        
        try:
            print("\n--- Probando una suma entre renglones inválida (mismo renglón) ---")
            print("\n en D R2 += R2")
            # Usando índices basados en 1
            self.D.suma_entre_renglones(r1=2, r2=2) 

        except (ValueError, TypeError) as e:
            print(f"✅ Error capturado correctamente: {e}")
            
        try:
            # Suma con dimensiones diferentes
            print("\n--- Probando una suma inválida (dimensiones diferentes) A+C ---")
            self.A + self.C
        except (ValueError, TypeError) as e:
            print(e)
        try:
            # Multiplicación con dimensiones incompatibles
            print("\n--- Probando una multiplicación inválida (dimensiones incompatibles) B*A ---")
            self.B * self.A
        except (ValueError, TypeError) as e:
            print(e)

def solicitar_matriz(nombre_matriz):
    """Solicita al usuario una matriz y la valida."""
    while True:
        matriz_str = input(f"\n➡️  Introduce la Matriz {nombre_matriz} (ej: [1, 2][3, 4]): ")
        try:
            matriz = Matriz(matriz_str)
            matriz.display(f"Matriz {nombre_matriz} ingresada")
            return matriz
        except (ValueError, TypeError) as e:
            print(f"❌ ERROR: Formato inválido. {e}. Inténtalo de nuevo.")

def solicitar_vector(nombre_vector): 
    """Solicita al usuario un vector y valida que lo sea."""
    while True:
        vector_str = input(f"\n➡️  Introduce el Vector {nombre_vector} (ej: [1, 2, 3]): ")
        try:
            vector = Matriz(vector_str)
            vector.es_vector("Entrada de vector") # Valida que sea 1xN o Nx1
            vector.display(f"Vector {nombre_vector} ingresado")
            return vector 
        except (ValueError, TypeError) as e:
            print(f"❌ ERROR: La entrada no es un vector válido. {e}. Inténtalo de nuevo.")



demo = demostracion()

print("\n" + "=" * 60)
print("🚀 MATRICES Y VECTORES".center(60))
print("=" * 60)

while True:
    print("\n" + "⚙️  ELIGE UNA OPERACIÓN".center(60))
    print("─" * 60)
    print(" 1. Matrices.Demostración  (ejemplos predefinidos)")
    print(" 2. Suma (A + B)")
    print(" 3. Suma con inverso aditivo (A + (-B))")
    print(" 4. Producto por escalar")
    print(" 5. Producto punto (V1 · V2)")
    print(" 6. Multiplicación (A * B)")
    print("\n--- Operaciones Elementales de Renglón (sobre Matriz A) ---")
    print(" 7. Suma  de renglones (Ri += Rj)")
    print(" 8. Producto de un renglon (Ri = k*Ri)")
    print("────────────────────────────────────────────────────────────")
    print(" 0. Salir")
    print("─" * 60)

    opcion = input("Elige una opción: ")

    
    matriz_a = None
    matriz_b = None
    v1 = None
    v2 = None

    if opcion == '0':
        print("\n👋 ¡Hasta luego!")
        break

    if opcion == '1':
        demo.matrices()
        continue

    if opcion in ['2','3', '4','5','6','7','8']:
        if opcion == '5':
            v1 = solicitar_vector("V1")
            v2 = solicitar_vector("V2")
        else:
            matriz_a = solicitar_matriz("A")
            if opcion in ['2','3','6']: # Estas opciones necesitan A y B
                matriz_b = solicitar_matriz("B")  
    else:
        print("❌ Opción no válida. Inténtalo de nuevo.")
        continue
        
    if opcion == '2':
        try:
            resultado = matriz_a + matriz_b
            resultado.display("Resultado A + B")
        except (ValueError, TypeError) as e:
            print(e)
    elif opcion == '3':
        try:
            inverso_b = -matriz_b
            inverso_b.display("Matriz -B (inverso aditivo de B)")
            resultado = matriz_a + inverso_b
            resultado.display("Resultado A + (-B)")
        except (ValueError, TypeError) as e:
            print(e)
    elif opcion == '4':
        try:
            escalar = randint(3, 10)  # Escalar aleatorio entre 1 y 10
            print(f"Escalar aleatorio: {escalar}")
            resultado = matriz_a.mult_escalar(escalar)
            resultado.display(f"Resultado {escalar} * A")
        except (ValueError, TypeError) as e:
            print(e)
    elif opcion == '5':
        try:
            pasos, resultado = v1.producto_punto(v2)
            
            print(f"📐 Resultado del producto punto: {resultado}")
            print(f"Cálculo: {' + '.join(pasos)} = {resultado}")
        except (ValueError, TypeError) as e:
            print(e)
    elif opcion == '6': 
        try:
            resultado = matriz_a * matriz_b
            resultado.display("Resultado A * B")
        except (ValueError, TypeError) as e:
            print(e)
    elif opcion == '7': #suma entre renglones
        while True:
            try:
                R_i = int(input(f"Renglón a modificar (Ri) [1-{matriz_a.filas}]: "))
                R_j = int(input(f"Renglón a sumar (Rj) [1-{matriz_a.filas}]: "))
                
                resultado = matriz_a.suma_entre_renglones(R_i, R_j)
                resultado.display(f"Resultado: R{R_i} = R{R_i} + R{R_j}")
                break
            except (ValueError, TypeError) as e:
                print(f"❌ ERROR: {e}")
            break
    elif opcion == '8': # producto de renglón 
        while True:
            try:
                R_i = int(input(f"Renglón a multiplicar (Ri) [1-{matriz_a.filas}]: "))
                escalar_str = input("Escalar 'k' (no puede ser cero): ")
                escalar = sympify(escalar_str)
                
                resultado = matriz_a.multiplicar_renglon_por_escalar(R_i, escalar)
                resultado.display(f"Resultado: R{R_i} = ({escalar})*R{R_i}")
                break
            except (ValueError, TypeError) as e:
                print(f"❌ ERROR: {e}")
            break
    
