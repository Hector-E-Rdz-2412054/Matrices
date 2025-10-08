from sympy import Matrix, symbols, sympify
import re

class Matriz:
    # Inicializa una matriz EXCLUSIVAMENTE desde un string.
    # Formato esperado: "[1, 2, 3] [4, 5, 6]"
    def __init__(self, matriz_str):
        if not isinstance(matriz_str, str):
            raise TypeError("La clase Matriz solo puede ser inicializada con un string. Ej: \"[1,2][3,4]\"")

        # Convertir strings a números o símbolos para obtener una matriz sympy
        self.matriz_sympy = self._obtener_matriz_simpy(matriz_str)

    @property
    def filas(self):
        return self.matriz_sympy.rows

    @property
    def columnas(self):
        return self.matriz_sympy.cols

    @classmethod
    def _desde_sympy(cls, matriz_sympy):
        """Constructor interno para crear una matriz desde una matriz de sympy"""
         # Crea una instancia vacía para no llamar al __init__ principal
        instance = cls.__new__(cls)
        instance.matriz_sympy = matriz_sympy
        return instance

    @property
    def shape(self):
        """Devuelve las dimensiones de la matriz como una tupla (filas, columnas)."""
        return (self.filas, self.columnas)
     
    def _es_matriz(self, operacion, otra):
        if not isinstance(otra, Matriz):
            raise TypeError(f"La operación {operacion} requiere otra Matriz")
        
        return True
    
    def _es_misma_dimension(self, otra, operacion):
        """Valida que las matrices tengan las mismas dimensiones"""
        self._es_matriz(operacion, otra)

        if (self.shape != otra.shape):
                raise ValueError(
                    f"❌ {operacion}: Dimensiones incompatibles. "
                    f"A {self.shape} vs B {otra.shape}"
                )
        return True
    
    #Valida que las columnas de A sean iguales a las filas de B para la multiplicación
    def _es_mul_posible(self, otra):
        """Valida que la multiplicación A×B sea posible"""
        self._es_matriz("multiplicación", otra)

        if self.columnas != otra.filas:
            raise ValueError(
                f"❌ Multiplicación: #columnas de A ({self.columnas}) debe igualar #filas de B ({otra.filas})"
            )
        return True
    
    def _es_cuadrada(self, operacion):
        """Valida que la matriz sea cuadrada"""
        if not self.matriz_sympy.is_square:
            raise ValueError(f"❌ {operacion}: La matriz debe ser cuadrada. Actual: {self.shape}")
        return True

    def _es_vector(self, operacion):
        """Valida que la matriz sea un vector (1xN o Nx1)""" # Changed to private helper method
        if not (self.filas == 1 or self.columnas == 1):
            raise ValueError(f"❌ {operacion}: La matriz debe ser un vector (1xN o Nx1). Actual: {self.shape}")
        return True
    
    # Convierte string como '[a,b] [c,d]' a lista de listas luego a una matriz sympy
    def _obtener_matriz_simpy(self, matriz_str):
        try:
            # Usar expresiones regulares para encontrar todas las filas en formato [...]
            # Esto maneja "[1,2][3,4]" y "[1, 2] [3, 4]"
            filas_str = re.findall(r'\[(.*?)\]', matriz_str)
            if not filas_str:
                raise ValueError("No se encontraron filas con formato [...] en el string.")
            
            lista_de_listas = []
            for i, row_str in enumerate(filas_str):
                elementos = row_str.split(',')
                lista = []
                
                for j, e in enumerate(elementos):
                    elemento = e.strip()
                    try:
                        # Intentar convertir a expresión sympy
                        parsed_elem = sympify(elemento)
                        lista.append(parsed_elem)
                    except:
                        raise ValueError(f"Elemento inválido en fila {i}, columna {j}: '{elemento}'")
                
                lista_de_listas.append(lista)
            
            # Validar que todas las filas tengan la misma longitud
            if lista_de_listas:
                first_row_len = len(lista_de_listas[0])
                for i, row in enumerate(lista_de_listas):
                    if len(row) != first_row_len:
                        raise ValueError(f"Todas las filas deben tener la misma longitud. Fila 0: {first_row_len}, Fila {i}: {len(row)}")
            
            #genero una matriz sympy
            return Matrix(lista_de_listas)
            
        except Exception as e:
            raise ValueError(f"Error parseando matriz: {e}")
    


    # Inverso aditivo:  -A
    def __neg__(self):
        try:
            inverso_aditivo_sympy = -self.matriz_sympy
            resultado = Matriz._desde_sympy(inverso_aditivo_sympy)
            return resultado
        except Exception as e:
            print(f"❌ Error en inverso aditivo: {e}")
        
    # Suma de matrices: A + B
    def __add__(self, otra):
        
        try:
            self._es_misma_dimension(otra, "Suma")
            resultado_sympy = self.matriz_sympy + otra.matriz_sympy
            resultado = Matriz._desde_sympy(resultado_sympy)
            return resultado
        
        except Exception as e:
            print(f"❌ Error en suma: {e}")
      
    # Resta de matrices: A - B = A + (-B)
    def __sub__(self, otra):
        try:
            self._es_misma_dimension(otra, "Resta")
            resultado_sympy = self.matriz_sympy - otra.matriz_sympy
            return Matriz._desde_sympy(resultado_sympy)
        except Exception as e:
            print(f"❌ Error en resta: {e}")
        

    def mult_escalar(self, escalar):
        """Multiplicación por escalar: k × A"""
        print(f"\n🎯 MULTIPLICACIÓN POR ESCALAR: {escalar} × A")
        self.display("Matriz original A")
        
        try:
            # Convertir scalar a expresión sympy si es string
            if isinstance(escalar, str):
                escalar = sympify(escalar)
            
            resultado_sympy = escalar * self.matriz_sympy
            resultado = Matriz._desde_sympy(resultado_sympy)
            resultado.display(f"Resultado {escalar} × A")
            return resultado
            
        except Exception as e:
            print(f"❌ Error en multiplicación escalar: {e}")
    
    def producto_punto(self, otra):
        """Producto punto (producto interno) entre dos vectores fila o columna"""
        
        try:
            self._es_vector("Producto punto") 
            otra._es_vector("Producto punto")
            
            # Convertir a vectores para el producto punto
            vec_A = self.matriz_sympy.T if self.cols == 1 else self.matriz_sympy
            vec_B = otra.matriz_sympy.T if otra.cols == 1 else otra.matriz_sympy
        
            # Asegurar misma dimensión
            if vec_A.cols != vec_B.cols:
                raise ValueError(f"Vectores de dimensiones diferentes: {vec_A.cols} vs {vec_B.cols}")
            
            # Calcular producto punto manualmente (elemento por elemento)
            result = 0
            calculation_steps = []
            
            for i in range(vec_A.cols):
                term = vec_A[0, i] * vec_B[0, i]
                result += term
                calculation_steps.append(f"({vec_A[0, i]} × {vec_B[0, i]})")
            return calculation_steps, result # Return both steps and result
            
        except Exception as e:
            print(f"❌ Error en producto punto: {e}")
    
    def renglon(self, row_index):
        """Devuelve un renglón específico como un nuevo objeto Matriz (1xN)"""
        print(f"\n🎯 OBTENER RENGLÓN {row_index}")
        self.display("Matriz original")
        
        try:
            # Validar índice de fila
            if row_index < 0 or row_index >= self.filas:
                raise ValueError(f"Índice de fila inválido: {row_index}. Rango válido: 0-{self.filas-1}")
            
            # Extraer fila específica
            row = self.matriz_sympy.row(row_index)
            row_matrix = Matrix([list(row)])  # Convertir a matriz 1xN
            resultado = Matriz._desde_sympy(row_matrix)
            
            return resultado
            
        except Exception as e:
            print(f"❌ Error obteniendo renglón: {e}")  

    def suma_renglon(self, row_index=None):
        """Suma de elementos de un renglón específico o de todos los renglones"""
        print(f"\n🎯 SUMA DE RENGLÓN{'S' if row_index is None else ''}")
        self.display("Matriz original")
        
        try:
            if row_index is not None:
                # Validar índice de fila
                if row_index < 0 or row_index >= self.filas:
                    raise ValueError(f"Índice de fila inválido: {row_index}. Rango válido: 0-{self.filas-1}")
                
                # Sumar fila específica
                row = self.matriz_sympy.row(row_index)
                row_sum = sum(row)
                calculation = " + ".join(str(elem) for elem in row)
                
                print(f"Fila {row_index}: [{calculation}] = {row_sum}")
                print(f"📊 Suma de fila {row_index}: {row_sum}")
                return row_sum
                
            else:
                # Sumar todas las filas
                row_sums = []
                print("Sumas por fila:")
                
                for i in range(self.filas):
                    row = self.matriz_sympy.row(i)
                    row_sum = sum(row)
                    calculation = " + ".join(str(elem) for elem in row)
                    row_sums.append(row_sum)
                    print(f"  Fila {i}: [{calculation}] = {row_sum}")
                
                print(f"📊 Vector de sumas por fila: {row_sums}")
                return row_sums
                
        except Exception as e:
            print(f"❌ Error en suma de renglón: {e}")
    
    def producto_renglon(self, row_index=None):
        """Producto de elementos de un renglón específico o de todos los renglones"""
        print(f"\n🎯 PRODUCTO DE RENGLÓN{'S' if row_index is None else ''}")
        self.display("Matriz original")
        
        try:
            if row_index is not None:
                # Validar índice de fila
                if row_index < 0 or row_index >= self.filas:
                    raise ValueError(f"Índice de fila inválido: {row_index}. Rango válido: 0-{self.filas-1}")
                
                # Producto de fila específica
                row = self.matriz_sympy.row(row_index)
                row_product = 1
                calculation_steps = []
                
                for elem in row:
                    row_product *= elem
                    calculation_steps.append(str(elem))
                
                calculation = " × ".join(calculation_steps)
                print(f"Fila {row_index}: [{calculation}] = {row_product}")
                print(f"📊 Producto de fila {row_index}: {row_product}")
                return row_product
                
            else:
                # Producto de todas las filas
                row_products = []
                print("Productos por fila:")
                
                for i in range(self.filas):
                    row = self.matriz_sympy.row(i)
                    row_product = 1
                    calculation_steps = []
                    
                    for elem in row:
                        row_product *= elem
                        calculation_steps.append(str(elem))
                    
                    calculation = " × ".join(calculation_steps)
                    row_products.append(row_product)
                    print(f"  Fila {i}: [{calculation}] = {row_product}")
                
                print(f"📊 Vector de productos por fila: {row_products}")
                return row_products
                
        except Exception as e:
            print(f"❌ Error en producto de renglón: {e}")
  
    def suma_entre_renglones(self, r1, r2, escalar=1):
        """
        Operación elemental 3: Sustitución (índices base 1).
        Suma un múltiplo de un renglón a OTRO renglón. R_r1 = R_r1 + escalar * R_r2.
        Devuelve una nueva matriz con el resultado.
        """
        print(f"\n🎯 SUSTITUCIÓN DE RENGLÓN: R{r1} = R{r1} + ({escalar})*R{r2}")
        self.display("Matriz Original")
        try:
            # Validar que los índices no sean iguales
            if r1 == r2: # Changed to 1-indexed
                raise ValueError("El renglón de origen y destino no pueden ser el mismo para esta operación.")

            # Validar que los índices (base 1) estén en el rango
            if not (1 <= r1 <= self.filas and 1 <= r2 <= self.filas): # Changed to 1-indexed
                raise ValueError(f"Índices de renglón fuera de rango. Válido: 1 a {self.filas}")

            # Crear una copia para no modificar la matriz original
            copia = self.matriz_sympy.copy()
            
            # Realizar la operación de fila (usando índices base 0 para sympy).
            copia.row_op(r1 - 1, lambda row_vec, i: row_vec + escalar * copia.row(r2 - 1)) # Changed to 1-indexed

            return Matriz._desde_sympy(copia)

        except Exception as e:
            raise e # Relanzar la excepción para que sea manejada externamente

    def multiplicar_renglon_por_escalar(self, r, escalar):
        """
        Operación elemental 2: Multiplicación por escalar (índice base 1).
        Multiplica un renglón por un escalar no nulo. R_r = escalar * R_r.
        Devuelve una nueva matriz con el resultado.
        """
        print(f"\n🎯 MULTIPLICAR RENGLÓN POR ESCALAR: R{r} = ({escalar})*R{r}")
        self.display("Matriz Original") # Added for consistency

        try:
            # Validar que el escalar no sea cero
            if sympify(escalar) == 0:
                raise ValueError("El escalar no puede ser cero para esta operación elemental.")

            # Validar que el índice (base 1) esté en el rango
            if not (1 <= r <= self.filas): # Changed to 1-indexed
                raise ValueError(f"Índice de renglón fuera de rango. Válido: 1 a {self.filas}")

            copia = self.matriz_sympy.copy()
            copia.row_op(r, lambda row_vec, i: row_vec * escalar)

            return Matriz._desde_sympy(copia)
        except Exception as e:
            raise e

    # Multiplicación de matrices: A × B
    def __mul__(self, otra):
        try:
            self._es_mul_posible(otra)
            resultado_sympy = self.matriz_sympy * otra.matriz_sympy
            return Matriz._desde_sympy(resultado_sympy)
        except Exception as e:
            print(f"❌ Error en multiplicación: {e}")
  
    def _element_to_string(self, element):
        """Convierte un elemento a un string legible para mostrar."""
        if hasattr(element, 'free_symbols') and element.free_symbols:
            # Es un símbolo o expresión de SymPy
            element_str = str(element)
            return element_str
        else:
            # Es un número u otro tipo
            return str(element)
        
    #Muestra la matriz
    def display(self, title="Matriz"):
        print(f"\n{title}  {self.shape[0]}×{self.shape[1]}")
        
        matrix_list = self.matriz_sympy.tolist()

        # Encontrar el ancho máximo para formatear
        max_width = 0
        for row in matrix_list:
            for element in row:
                element_str = self._element_to_string(element)
                max_width = max(max_width, len(element_str))
        
        # Mostrar matriz
        for row in matrix_list:
            row_str = "│ "
            for element in row:
                element_str = self._element_to_string(element)
                # Alinear cada elemento
                padded = element_str.center(max_width + 2)
                row_str += padded
            row_str += "│"
            print(row_str)
       

    def __str__(self):
        """Representación string de la matriz"""
        rows_str_list = []
        for row in self.matriz_sympy.tolist():
            row_elementos = [self._element_to_string(elem) for elem in row]
            rows_str_list.append("[" + ", ".join(row_elementos) + "]")
        return " ".join(rows_str_list)