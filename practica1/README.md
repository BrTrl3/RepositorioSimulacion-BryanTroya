# Práctica 1 - Modelo de Posibilidad de Lluvia

**Materia:** Simulación
**Autor:** Bryan Troya

## 1. Descripción del proyecto

Este proyecto implementa un **modelo de simulación para estimar la posibilidad de lluvia** a partir de tres variables meteorológicas: humedad, nubosidad y temperatura.

El sistema calcula un índice de posibilidad de lluvia con la fórmula:

```
I = 0.5·H + 0.3·N + 0.2·Tf
```

donde `H` es la humedad normalizada, `N` la nubosidad normalizada y `Tf` el factor de temperatura obtenido de una tabla con interpolación lineal.

El problema que resuelve es **comparar el comportamiento del modelo original (pesos fijos) contra un modelo ajustado con pesos aleatorios normalizados**, mostrando los resultados en una tabla por hora, en gráficas y en un archivo CSV, para analizar la sensibilidad del índice frente a la variación de las variables y de los pesos.

## 2. Tecnologías utilizadas

| Tecnología | Versión | Uso |
| :--- | :--- | :--- |
| ![Python](https://img.shields.io/badge/Python-3.10+-blue) | 3.10+ | Lenguaje principal |
| ![NumPy](https://img.shields.io/badge/NumPy-1.24+-green) | 1.24+ | Generación de pesos aleatorios y operaciones numéricas |
| ![Matplotlib](https://img.shields.io/badge/Matplotlib-3.7+-orange) | 3.7+ | Gráficas comparativas y de influencia |

> El proyecto sigue el patrón de arquitectura **MVC** (Modelo - Vista - Controlador).

## 3. Instalación

1. Clonar el repositorio:

```bash
git clone https://github.com/BrTrl3/RepositorioSimulacion-BryanTroya.git
cd RepositorioSimulacion-BryanTroya/practica1
```

2. Crear y activar el entorno virtual:

```bash
# Crear entorno virtual (recomendado)
python -m venv .venv

# Activar entorno (Windows PowerShell)
.\.venv\Scripts\Activate.ps1

# Activar entorno (Linux/Mac)
source .venv/bin/activate
```

> Si PowerShell bloquea la activación, ejecute antes `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`; solo afecta a esa ventana. En Linux/Mac, cree el entorno con `python3` en lugar de `python`.

3. Instalar dependencias:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

## 4. Configuración y Uso

Ejecutar la simulación desde la carpeta `practica1`:

```bash
python -m python.main
```

Al ejecutar, el programa:

1. Genera **tres pesos aleatorios normalizados** (su suma es 1) para el modelo ajustado. La semilla es fija (`42`) para que los resultados sean reproducibles.
2. Calcula el índice para cada hora registrada (06:00 a 22:00) con el **modelo original** y el **modelo ajustado**.
3. Muestra una tabla con las columnas `H`, `N`, `Tf`, índice original, estado original, índice ajustado y estado ajustado.
4. Clasifica cada índice en un estado:

| Rango del índice | Estado |
| :--- | :--- |
| `I < 0.40` | Sin lluvia |
| `0.40 ≤ I < 0.60` | Baja posibilidad |
| `0.60 ≤ I < 0.75` | Lluvia probable |
| `I ≥ 0.75` | Lluvia |

5. Genera y guarda en `resultados/`:

| Archivo | Contenido |
| :--- | :--- |
| `01_comparacion.png` | Modelo original vs modelo ajustado con los límites de clasificación |
| `02_variables.png` | Comportamiento de `H`, `N` y `Tf` durante el día |
| `03_influencia_parametros.png` | Influencia de cada variable en el índice |
| `tabla_resultados.csv` | Tabla completa de resultados por hora |

> La semilla fija hace reproducible el ajuste. Para obtener pesos distintos en cada ejecución, cambie `SEMILLA_POR_DEFECTO` en `python/modelo/modelo.py`.

## 5. Estructura del proyecto

```
practica1/
├── python/                  # Paquete principal (código fuente Python)
│   ├── main.py              # Punto de entrada de la simulación
│   ├── modelo/              # Lógica de negocio (MVC)
│   │   ├── datos.py         #   Datos meteorológicos por hora (H, N, T)
│   │   └── modelo.py        #   Cálculo del índice, pesos y estados
│   ├── controlador/         # Controlador (MVC)
│   │   └── controlador.py   #   Orquesta modelo y vista
│   └── vista/               # Presentación (MVC)
│       ├── vista.py         #   Salida por consola (tabla y pesos)
│       ├── graficas.py      #   Gráficas con Matplotlib
│       └── reportes.py      #   Exportación de la tabla a CSV
├── resultados/              # Gráficas y CSV generados al ejecutar
├── APE 1-Bryan-Troya.pdf    # Informe de la práctica
├── requirements.txt         # Dependencias del proyecto
├── .gitignore               # Archivos ignorados por Git
└── README.md                # Este archivo
```

## 6. Información adicional

### Características clave

- Patrón **MVC** bien separado: datos, cálculo, control y presentación.
- **Ajuste aleatorio normalizado**: los pesos generados siempre suman 1 (se verifica en cada ejecución).
- **Interpolación lineal** del factor de temperatura para valores no presentes en la tabla (por ejemplo, 15 °C y 17 °C).
- Tabla con las variables normalizadas `H` y `N`, tal como solicita la guía.
- Gráficas guardadas automáticamente en `resultados/` con los límites de clasificación.

### Licencia

Proyecto académico para la materia de **Simulación**. Uso educativo.
