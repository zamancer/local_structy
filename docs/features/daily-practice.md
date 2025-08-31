# Plan de Entrenamiento: Fundamentos DSA en Python

## Semana 1: Operaciones con Arrays/Listas

### Día 1-2: Segmentación (Slicing)

**Objetivo**: Dominar todas las formas de segmentar arrays en Python

**Ejercicios básicos** (15-20 repeticiones cada uno):

1. **Slicing básico**:

   ```python
   arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
   # Practica extraer:
   # - Primeros 3 elementos
   # - Últimos 3 elementos
   # - Elementos del índice 2 al 6
   # - Cada segundo elemento
   # - Invertir el array
   ```

2. **Slicing con step negativo**:

   ```python
   # Extraer elementos en reversa con diferentes pasos
   # arr[::2], arr[::-1], arr[8:2:-2]
   ```

3. **Slicing condicional**:
   ```python
   # Combinar slicing con condiciones
   # arr[:5] si len(arr) > 5 else arr
   ```

**Mini-ejercicios prácticos**:

- Dividir un array en dos mitades
- Obtener los primeros n elementos pares
- Rotar un array k posiciones
- Extraer subarray sin el primer y último elemento

### Día 3-4: Búsqueda en Arrays

**Objetivo**: Dominar patrones de búsqueda comunes

**Ejercicios básicos**:

1. **Búsqueda de elementos**:

   ```python
   arr = [3, 1, 4, 1, 5, 9, 2, 6, 5]
   # Practica encontrar:
   # - Primer índice de un elemento
   # - Todos los índices de un elemento
   # - Elemento más cercano a un valor target
   # - Dos números que sumen un target
   ```

2. **Búsqueda con condiciones**:
   ```python
   # Encuentra el primer/último elemento que cumple una condición
   # Cuenta elementos que cumplen una condición
   # Verifica si existe al menos un elemento que cumple condición
   ```

**Patrones a memorizar**:

- `for i, val in enumerate(arr):`
- `for i in range(len(arr)):`
- `arr.index(val)` vs manejo manual con try/except
- `val in arr` vs búsqueda manual

### Día 5-7: Ciclos y Iteración

**Objetivo**: Decidir automáticamente entre for/range/enumerate

**Ejercicios de decisión** (practica 50+ veces):

```python
# Para cada escenario, escribe el ciclo más eficiente:
scenarios = [
    "Imprimir todos los valores",
    "Imprimir índice y valor",
    "Modificar elementos en su lugar",
    "Iterar solo índices pares",
    "Iterar desde el final hacia el inicio",
    "Comparar elemento actual con el siguiente",
    "Sumar todos los elementos",
    "Encontrar el índice del máximo"
]
```

**Reglas a memorizar**:

- Solo valores → `for val in arr:`
- Necesitas índice → `for i, val in enumerate(arr):`
- Solo índices → `for i in range(len(arr)):`
- Rango específico → `for i in range(start, end):`
- Modificación in-place → siempre usar índices

## Semana 2: Sets y HashMaps (Diccionarios)

### Día 8-10: Operaciones con Sets

**Objetivo**: Fluidez total con sets para eliminar duplicados y membership testing

**Ejercicios básicos**:

1. **Creación y conversión**:

   ```python
   # Practica crear sets de diferentes formas
   # set(), set(lista), {1,2,3}, set comprehension
   ```

2. **Operaciones fundamentales** (50 repeticiones):
   ```python
   set1 = {1, 2, 3, 4, 5}
   set2 = {4, 5, 6, 7, 8}
   # Unión, intersección, diferencia, diferencia simétrica
   # add(), remove(), discard(), pop(), clear()
   ```

**Mini-ejercicios**:

- Eliminar duplicados de una lista
- Encontrar elementos comunes entre dos listas
- Verificar si dos listas tienen elementos en común
- Contar elementos únicos en múltiples listas

### Día 11-13: HashMaps (Diccionarios)

**Objetivo**: Usar diccionarios eficientemente para conteo y mapeo

**Ejercicios básicos**:

1. **Patterns de inicialización**:

   ```python
   # Practica estos patterns:
   from collections import defaultdict, Counter

   # dict(), {}, dict comprehension
   # defaultdict(int), defaultdict(list)
   # Counter(lista)
   ```

2. **Operaciones comunes** (100+ repeticiones):
   ```python
   # get() vs [], setdefault()
   # items(), keys(), values()
   # Verificar existencia de keys
   # Incrementar contadores
   ```

**Mini-ejercicios**:

- Contar frecuencia de caracteres
- Agrupar elementos por algún criterio
- Crear mapeo inverso (key↔value)
- Encontrar el elemento más frecuente

### Día 14: Combinando Sets y Dicts

**Ejercicios de integración**:

- Usar set para keys únicos de un dict
- Usar dict para mapear elements de un set
- Eliminar duplicados manteniendo orden con dict

## Semana 3: Heaps (Colas de Prioridad)

### Día 15-17: Min Heap con heapq

**Objetivo**: Dominar heapq para encontrar elementos mínimos

**Ejercicios básicos**:

1. **Operaciones fundamentales** (50+ repeticiones):

   ```python
   import heapq
   heap = []

   # heappush(), heappop(), heappushpop()
   # heapify(), nlargest(), nsmallest()
   ```

2. **Patrones comunes**:
   ```python
   # Encontrar k elementos más pequeños
   # Mantener running median
   # Merge k sorted arrays
   ```

### Día 18-20: Max Heap (trucos con negación)

**Objetivo**: Simular max heap invirtiendo signos

**Ejercicios básicos**:

```python
# Practica el patrón de negación para max heap
max_heap = []
heapq.heappush(max_heap, -value)
max_val = -heapq.heappop(max_heap)
```

**Mini-ejercicios**:

- Top K elementos más grandes
- Encontrar el K-th elemento más grande
- Priority queue con prioridades custom

### Día 21: Heap con objetos complejos

```python
# Usar tuplas para prioridades
heapq.heappush(heap, (priority, data))

# Usar dataclasses con __lt__
from dataclasses import dataclass
```

## Semana 4: Integración y Patrones Avanzados

### Día 22-24: Combinando estructuras de datos

**Ejercicios de integración**:

- Dict + Heap para LRU cache básico
- Set + List para eliminar duplicados manteniendo orden
- Dict + List para agrupar y ordenar

### Día 25-27: Patrones de iteración avanzados

```python
# zip(), zip_longest()
# itertools.combinations(), permutations()
# all(), any() con generators
# sorted() con key functions
```

### Día 28: Assessment y ajustes

**Ejercicios de velocidad**:

- Implementar 20 funciones simples en 10 minutos
- Cada función usa una estructura de datos diferente
- Focus en sintaxis perfecta, no algoritmos complejos

## Ejercicios Diarios de Memoria Muscular (15 min/día)

### Rutina Matutina:

```python
# 1. Slicing drill (2 min)
arr = list(range(10))
# arr[:3], arr[-3:], arr[::2], arr[::-1]

# 2. Dict operations drill (3 min)
d = {}
# d.get(key, default), d.setdefault(key, value)
# if key in d, d[key] = d.get(key, 0) + 1

# 3. Heap operations drill (2 min)
import heapq
h = []
# heappush, heappop, len(h), h[0]

# 4. Set operations drill (3 min)
s1, s2 = set(), set()
# add, remove, union, intersection

# 5. Loop patterns drill (5 min)
# for i in range(len(arr))
# for i, val in enumerate(arr)
# for val in arr
```

## Notas Importantes:

### Cuándo usar cada patrón de ciclo:

- **`for val in arr:`** → Solo necesitas el valor
- **`for i, val in enumerate(arr):`** → Necesitas índice Y valor
- **`for i in range(len(arr)):`** → Solo necesitas índice O modificas in-place
- **`for i in range(start, end):`** → Rango específico de índices

### Memory tricks:

- **heapq es min-heap** → Para max-heap, usar números negativos
- **dict.get() nunca falla** → Siempre preferir sobre dict[key] cuando sea posible
- **set() es O(1) para lookup** → Usar cuando necesites verificar existencia rápido
- **enumerate() cuando necesites AMBOS** → índice y valor

# Sistema de Rutina Diaria: Aprendizaje + Mixed Recall (44 días)

## Estructura General de la Hora Diaria

### Formato de Sesión (60 minutos):

- **10 min**: Warm-up (Mixed Recall de días anteriores)
- **35 min**: Contenido nuevo del día
- **10 min**: Consolidación (practica mixta del día actual)
- **5 min**: Quick review y planificación del día siguiente

## Patrón de Mixed Recall por Fases

### Fase 1: Días 1-14 (Fundamentos)

**Contenido nuevo por día**: Arrays → Sets → Dicts → Heaps básicos

**Mixed Recall Schedule**:

- **Día 1**: Solo contenido nuevo (Arrays slicing)
- **Día 2**: 70% nuevo + 30% Día 1
- **Día 3**: 70% nuevo + 20% Día 2 + 10% Día 1
- **Día 4**: 70% nuevo + 20% Día 3 + 10% Día 1-2 (random)
- **Día 5+**: 70% nuevo + 30% revisión de días (1, 2, 4 días atrás)

### Fase 2: Días 15-28 (Heaps y combinaciones)

**Mixed Recall intensificado**:

- **60% contenido nuevo**
- **25% revisión de últimos 3-5 días**
- **15% revisión aleatoria de Fase 1**

### Fase 3: Días 29-37 (Integración)

**Mixed Recall dominante**:

- **40% contenido nuevo**
- **35% revisión reciente (últimos 5 días)**
- **25% revisión aleatoria de todo lo anterior**

### Fase 4: Días 38-44 (Consolidación total)

**Pure Mixed Recall**:

- **20% contenido nuevo (patrones avanzados)**
- **80% práctica mixta de todo**

## Generador de Rutina Diaria

### Template por Día:

```
DÍA X - [TEMA PRINCIPAL]

WARM-UP (10 min):
□ Quick drill: [Tema de hace 1 día]
□ Quick drill: [Tema de hace 2 días]
□ Quick drill: [Tema de hace 4 días]
□ Quick drill: [Tema aleatorio de hace 1+ semanas]

CONTENIDO NUEVO (35 min):
□ [Ejercicios específicos del día]
□ [Mini-ejercicios del tema]
□ [Patrones a memorizar]

CONSOLIDACIÓN (10 min):
□ Combinar tema de hoy con 2-3 temas anteriores
□ Speed drill: implementar 5 funciones pequeñas mezclando conceptos

REVIEW (5 min):
□ ¿Qué se sintió difícil hoy?
□ ¿Qué necesita más práctica mañana?
```

## Sistema de Tracking de Dominancia

### Niveles por tema:

- **🔴 Rojo**: Recién aprendido, necesita práctica diaria
- **🟡 Amarillo**: Funcional pero lento, necesita práctica cada 2-3 días
- **🟢 Verde**: Automático, práctica semanal suficiente
- **⚫ Negro**: Maestría total, práctica quincenal

### Algoritmo de Mixed Recall:

```python
def get_daily_review_topics(day_number, topic_mastery_levels):
    topics_to_review = []

    # Revisión obligatoria reciente (últimos 3 días)
    topics_to_review.extend(get_recent_topics(3))

    # Revisión por nivel de dominancia
    red_topics = filter_by_level(topic_mastery_levels, 'red')
    yellow_topics = filter_by_level(topic_mastery_levels, 'yellow')
    green_topics = filter_by_level(topic_mastery_levels, 'green')

    # Red: cada día, Yellow: cada 2-3 días, Green: cada semana
    topics_to_review.extend(select_by_schedule(red_topics, daily=True))
    topics_to_review.extend(select_by_schedule(yellow_topics, every=2))
    topics_to_review.extend(select_by_schedule(green_topics, every=7))

    return randomize(topics_to_review)
```

## Ejercicios por Categoría (para Mixed Recall)

### Arrays (Quick Drills - 2 min cada uno):

1. **Slicing Drill**: `arr[start:end:step]` con 5 variaciones
2. **Search Drill**: Encontrar elemento, índice, todos los índices
3. **Loop Drill**: for/enumerate/range decision en 5 escenarios

### Sets (Quick Drills - 2 min cada uno):

1. **Operations Drill**: union, intersection, difference en 3 ejemplos
2. **Membership Drill**: in, add, remove, discard con edge cases
3. **Conversion Drill**: list→set→list con duplicados

### Dicts (Quick Drills - 2 min cada uno):

1. **Access Drill**: get(), [], setdefault() en 5 casos
2. **Counter Drill**: Contar frecuencias de 3 maneras diferentes
3. **Grouping Drill**: defaultdict(list) para agrupar datos

### Heaps (Quick Drills - 2 min cada uno):

1. **Min Heap Drill**: push, pop, peek en secuencia
2. **Max Heap Drill**: Mismo pero con negación
3. **K Elements Drill**: nlargest, nsmallest, manual heap

## Ejemplo de Semana Completa (Días 8-14):

### Día 8 - Sets Básicos

**Warm-up**: Arrays slicing (día 7) + Dict creation (día 5) + Random (día 2)
**Nuevo**: Set creation, basic operations
**Consolidación**: Usar sets para filtrar duplicados en arrays

### Día 9 - Set Operations

**Warm-up**: Sets básicos (día 8) + Arrays search (día 6) + Random (día 3)
**Nuevo**: Union, intersection, difference
**Consolidación**: Combinar sets con dict para contar únicos por grupo

### Día 10 - Set Integration

**Warm-up**: Set ops (día 9) + Sets básicos (día 8) + Arrays loops (día 4)
**Nuevo**: Set comprehensions, frozenset
**Consolidación**: Speed challenge: 5 funciones usando arrays+sets

### Etc...

## Métricas de Progreso

### Tracking diario:

- **Tiempo por ejercicio** (debe disminuir)
- **Errores de sintaxis** (debe tender a 0)
- **"Tiempo de decisión"** (cuánto tardas en decidir qué estructura usar)

### Assessment semanal:

- **Speed test**: 20 mini-funciones en 15 minutos
- **Mixed challenge**: Problema que requiere 3+ estructuras diferentes
- **Blind coding**: Escribir patrones comunes sin referencia

## Reglas del Sistema:

1. **Nunca saltes el warm-up**: Los 10 minutos iniciales son críticos para activar memoria
2. **Respeta los niveles**: Un tema en rojo DEBE practicarse diario hasta volverse amarillo
3. **Randomiza conscientemente**: No caigas en patterns predecibles de revisión
4. **Mide velocidad**: Si un drill toma más tiempo del asignado, baja el nivel de dominancia
5. **Conecta conceptos**: En consolidación, siempre combina 2+ temas

Este sistema te garantiza que después de 44 días no solo conocerás todas las operaciones, sino que las tendrás en "memoria muscular mental" y podrás aplicarlas instantáneamente en cualquier problema de Leetcode.

---

# Plan de Implementación en Local Structy

## Estructura de Ejercicios por Semana

### Semana 1: Arrays/Listas (Días 1-7)

**Directorio**: `exercises/` (con prefijo week1)

#### Día 1-2: Slicing

- `week1-day01-slicing-basics/` - Operaciones básicas de slicing
- `week1-day02-slicing-advanced/` - Step negativo y slicing condicional

#### Día 3-4: Búsqueda

- `week1-day03-array-search/` - Búsqueda de elementos y índices
- `week1-day04-search-conditions/` - Búsqueda con condiciones

#### Día 5-7: Ciclos

- `week1-day05-loop-patterns/` - Patrones básicos de iteración
- `week1-day06-loop-decision/` - Decidir entre for/range/enumerate
- `week1-day07-loop-mastery/` - Speed drill de loops

### Semana 2: Sets y HashMaps (Días 8-14)

**Directorio**: `exercises/` (con prefijo week2)

#### Día 8-10: Sets

- `week2-day08-sets-basics/` - Creación y operaciones básicas
- `week2-day09-sets-operations/` - Unión, intersección, diferencia
- `week2-day10-sets-integration/` - Mini-ejercicios prácticos

#### Día 11-13: Diccionarios

- `week2-day11-dict-patterns/` - Patterns de inicialización
- `week2-day12-dict-operations/` - get(), setdefault(), Counter
- `week2-day13-dict-applications/` - Conteo y mapeo práctico

#### Día 14: Combinación

- `week2-day14-sets-dicts-combo/` - Ejercicios de integración

### Semana 3: Heaps (Días 15-21)

**Directorio**: `exercises/` (con prefijo week3)

#### Día 15-17: Min Heap

- `week3-day15-heap-basics/` - heappush, heappop, heappushpop
- `week3-day16-heap-patterns/` - K elementos más pequeños
- `week3-day17-heap-applications/` - Merge k arrays, running median

#### Día 18-20: Max Heap

- `week3-day18-max-heap-simulation/` - Negación para max heap
- `week3-day19-max-heap-patterns/` - Top K elementos más grandes
- `week3-day20-custom-priority/` - Priority queue customizada

#### Día 21: Heaps Avanzados

- `week3-day21-heap-objects/` - Tuplas y objetos complejos

### Semana 4: Integración (Días 22-28)

**Directorio**: `exercises/` (con prefijo week4)

#### Día 22-24: Combinaciones

- `week4-day22-dict-heap-combo/` - Dict + Heap para LRU básico
- `week4-day23-multi-structure/` - Set + List + Dict
- `week4-day24-integration-challenge/` - Problemas complejos

#### Día 25-27: Patrones Avanzados

- `week4-day25-itertools/` - zip, combinations, permutations
- `week4-day26-advanced-patterns/` - all(), any(), sorted() con keys
- `week4-day27-performance/` - Optimización y mejores prácticas

#### Día 28: Assessment

- `week4-day28-final-assessment/` - Speed test y evaluación

## Mapeo de Ejercicios por Día

### Semana 1 - Ejercicios Específicos

#### Día 1: `week1-day01-slicing-basics`

```python
# exercise.py
def extract_elements(arr, operation):
    """Extraer elementos según diferentes operaciones de slicing"""

def slice_practice(arr):
    """Practicar múltiples operaciones de slicing en un array"""

def array_manipulation(arr, start, end, step):
    """Manipular array con parámetros de slicing"""
```

#### Día 2: `day02-slicing-advanced`

```python
# exercise.py
def reverse_slice(arr, step):
    """Slicing con step negativo"""

def conditional_slice(arr, condition):
    """Slicing basado en condiciones"""

def array_split(arr):
    """Dividir array en mitades usando slicing"""
```

#### Día 3: `day03-array-search`

```python
# exercise.py
def find_all_indices(arr, target):
    """Encontrar todos los índices de un elemento"""

def two_sum(arr, target):
    """Encontrar dos números que sumen target"""

def closest_element(arr, target):
    """Encontrar elemento más cercano a target"""
```

#### Día 4: `day04-search-conditions`

```python
# exercise.py
def find_first_condition(arr, condition_func):
    """Primer elemento que cumple condición"""

def count_condition(arr, condition_func):
    """Contar elementos que cumplen condición"""

def any_condition(arr, condition_func):
    """Verificar si existe elemento que cumple condición"""
```

#### Día 5: `day05-loop-patterns`

```python
# exercise.py
def print_values(arr):
    """Imprimir todos los valores - usar for val in arr"""

def print_index_value(arr):
    """Imprimir índice y valor - usar enumerate"""

def modify_inplace(arr, multiplier):
    """Modificar elementos in-place - usar range(len())"""
```

#### Día 6: `day06-loop-decision`

```python
# exercise.py
def loop_decision_drill(scenario):
    """
    Dado un escenario, decidir qué tipo de loop usar:
    - 'values_only': for val in arr
    - 'index_and_value': enumerate
    - 'index_only': range(len())
    - 'specific_range': range(start, end)
    """

def sum_all_elements(arr):
    """Sumar elementos - decidir mejor loop"""

def find_max_index(arr):
    """Encontrar índice del máximo - decidir mejor loop"""
```

#### Día 7: `day07-loop-mastery`

```python
# exercise.py
def speed_drill_loops(tasks):
    """Speed drill: implementar 10 mini-funciones con diferentes loops"""

def compare_adjacent(arr):
    """Comparar cada elemento con el siguiente"""

def iterate_backwards(arr):
    """Iterar desde el final hacia el inicio"""
```

### Semana 2 - Ejercicios Específicos

#### Día 8: `day08-sets-basics`

```python
# exercise.py
def remove_duplicates(lst):
    """Eliminar duplicados usando set"""

def set_creation_drill(data):
    """Practicar diferentes formas de crear sets"""

def basic_set_operations(s, element):
    """add, remove, discard, pop en sets"""
```

#### Día 9: `day09-sets-operations`

```python
# exercise.py
def common_elements(list1, list2):
    """Elementos comunes usando intersección"""

def all_unique_elements(list1, list2):
    """Todos los elementos únicos usando unión"""

def elements_only_in_first(list1, list2):
    """Elementos solo en primera lista usando diferencia"""
```

#### Día 10: `day10-sets-integration`

```python
# exercise.py
def has_common_elements(list1, list2):
    """Verificar si dos listas comparten elementos"""

def unique_count_multiple_lists(lists):
    """Contar elementos únicos en múltiples listas"""

def set_comprehension_drill(data):
    """Practicar set comprehensions"""
```

#### Día 11: `day11-dict-patterns`

```python
# exercise.py
def dict_initialization_drill():
    """Practicar dict(), {}, defaultdict, Counter"""

def safe_dict_access(d, key, default):
    """Usar get() vs [] correctamente"""

def increment_counter(d, key):
    """Incrementar contador usando setdefault"""
```

#### Día 12: `day12-dict-operations`

```python
# exercise.py
def char_frequency(text):
    """Contar frecuencia de caracteres"""

def group_by_criteria(items, key_func):
    """Agrupar elementos por criterio"""

def most_frequent_element(lst):
    """Encontrar elemento más frecuente"""
```

#### Día 13: `day13-dict-applications`

```python
# exercise.py
def create_inverse_mapping(d):
    """Crear mapeo inverso key↔value"""

def merge_dicts_with_sum(dict1, dict2):
    """Mergear diccionarios sumando valores"""

def dict_from_two_lists(keys, values):
    """Crear diccionario desde dos listas"""
```

### Semana 3 - Ejercicios Específicos

#### Día 15: `day15-heap-basics`

```python
# exercise.py
import heapq

def heap_operations_drill():
    """Practicar heappush, heappop, heappushpop"""

def find_k_smallest(arr, k):
    """Encontrar k elementos más pequeños"""

def heap_sort_simulation(arr):
    """Simular heap sort con heapq"""
```

#### Día 16: `day16-heap-patterns`

```python
# exercise.py
def running_median(stream):
    """Mantener mediana usando dos heaps"""

def k_closest_to_target(arr, target, k):
    """K elementos más cercanos a target"""

def merge_k_sorted_lists(lists):
    """Merge k listas ordenadas con heap"""
```

#### Día 18: `day18-max-heap-simulation`

```python
# exercise.py
def max_heap_drill():
    """Simular max heap con negación"""

def k_largest_elements(arr, k):
    """K elementos más grandes usando max heap"""

def kth_largest_element(arr, k):
    """K-th elemento más grande"""
```

## Plan de Ejecución Diario

### Comando Base para cada día:

```bash
# Crear ejercicio del día
mkdir -p exercises/week1-day01-slicing-basics
cd exercises/week1-day01-slicing-basics

# Crear archivos
touch exercise.py solution.py tests.py instructions.md

# Ejecutar ejercicio
python3 ../runner.py run week1-day01-slicing-basics

# Probar contra test cases
python3 ../runner.py submit week1-day01-slicing-basics
```

### Rutina Diaria (60 minutos):

#### Estructura de cada sesión:

1. **Warm-up (10 min)**:

   ```bash
   python3 runner.py run [ejercicio-de-hace-1-dia]
   python3 runner.py run [ejercicio-de-hace-2-dias]
   python3 runner.py run [ejercicio-aleatorio-anterior]
   ```

2. **Contenido nuevo (35 min)**:

   ```bash
   # Implementar exercise.py del día actual
   python3 runner.py run [ejercicio-del-dia]

   # Ajustar hasta que funcione
   python3 runner.py submit [ejercicio-del-dia]
   ```

3. **Consolidación (10 min)**:

   ```bash
   # Speed drill combinando 2-3 ejercicios anteriores
   python3 runner.py run [ejercicio-combo]
   ```

4. **Review (5 min)**:
   - Actualizar nivel de dominancia en tracking
   - Planificar ejercicios para mañana

### Sistema de Tracking:

Crear archivo `progress.md` para trackear:

- 🔴 Ejercicios que necesitan práctica diaria
- 🟡 Ejercicios funcionales pero lentos
- 🟢 Ejercicios automáticos
- ⚫ Ejercicios con maestría total

### Comandos de Implementación:

#### Para crear todos los directorios:

```bash
# Ejemplos específicos para Semana 1
mkdir -p exercises/{week1-day01-slicing-basics,week1-day02-slicing-advanced,week1-day03-array-search,week1-day04-search-conditions,week1-day05-loop-patterns,week1-day06-loop-decision,week1-day07-loop-mastery}

# Semana 2
mkdir -p exercises/{week2-day08-sets-basics,week2-day09-sets-operations,week2-day10-sets-integration,week2-day11-dict-patterns,week2-day12-dict-operations,week2-day13-dict-applications,week2-day14-sets-dicts-combo}
```

#### Para ejecutar rutina diaria:

```bash
# Script diario sugerido
#!/bin/bash
echo "=== DÍA $1 - WARM UP ==="
python3 runner.py run [ejercicio-previo-1]
python3 runner.py run [ejercicio-previo-2]

echo "=== CONTENIDO NUEVO ==="
python3 runner.py run $1
python3 runner.py submit $1

echo "=== CONSOLIDACIÓN ==="
# Speed drill personalizado
```

### Métricas a Trackear:

- Tiempo por ejercicio (objetivo: < 5 min por speed drill)
- Errores de sintaxis (objetivo: 0)
- Tests pasados/fallidos
- Nivel de dominancia por tema

Este plan te permite implementar sistemáticamente tu entrenamiento DSA usando la infraestructura de tu repositorio local_structy, con una progresión clara y métricas de seguimiento.
