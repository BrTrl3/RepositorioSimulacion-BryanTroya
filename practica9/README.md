# Práctica 9 - Generación de Variables Aleatorias con Aceptación-Rechazo de Von Neumann

**Materia:** Simulación
**Autor:** Bryan Troya

## 1. Descripción del proyecto

Este proyecto implementa el **método de aceptación-rechazo de Von Neumann** para generar variables aleatorias que siguen una distribución objetivo `f(x)` a partir de una distribución propuesta `g(x)` fácil de muestrear:

```
1. Generar un candidato X ~ g(x) y un U ~ U(0,1)
2. Aceptar X si  U ≤ f(X) / (M · g(X)),  con  M = max f(x)/g(x)
3. Eficiencia:   E = (NA / NG) · 100      Eficiencia teórica = (1/M) · 100
```

Se usa la propuesta uniforme `g(x) = 1` en [0, 1] con dos distribuciones objetivo:

| Distribución objetivo | M | Criterio | Eficiencia teórica |
| :--- | :---: | :---: | :---: |
| `f(x) = 2x` | 2 | `U ≤ X` | 50 % |
| `f(x) = 3x²` (actividad complementaria) | 3 | `U ≤ X²` | 33.33 % |

Los números uniformes se obtienen con el generador congruencial lineal de las prácticas anteriores (a = 1664525, c = 1013904223, m = 2³², semilla 12345). Cada simulación se ejecuta con N = 1 000, 5 000 y 10 000 candidatos para comparar la eficiencia experimental con la teórica, visualizar los candidatos aceptados y rechazados y contrastar el histograma de la muestra con la curva de `f(x)`.

La práctica se implementa en **Python** y en **Java**.

## 2. Tecnologías utilizadas

| Tecnología | Versión | Uso |
| :--- | :--- | :--- |
| ![Python](https://img.shields.io/badge/Python-3.10+-blue) | 3.10+ | Lenguaje principal |
| ![NumPy](https://img.shields.io/badge/NumPy-1.24+-green) | 1.24+ | Operaciones numéricas |
| ![Pandas](https://img.shields.io/badge/Pandas-2.0+-purple) | 2.0+ | Tablas y archivos CSV |
| ![Matplotlib](https://img.shields.io/badge/Matplotlib-3.7+-orange) | 3.7+ | Dispersión, histogramas y curvas |
| Java (JDK) | 11+ | Implementación equivalente |
| unittest | estándar | Pruebas automatizadas |

> El proyecto sigue el patrón de arquitectura **MVC** (Modelo - Vista - Controlador) tanto en Python como en Java.

## 3. Instalación

1. Clonar el repositorio:

```bash
git clone https://github.com/BrTrl3/RepositorioSimulacion-BryanTroya.git
cd RepositorioSimulacion-BryanTroya/practica9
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

4. Verificar que Java esté instalado (necesario para la versión Java y la comparación):

```bash
java -version
javac -version
```

## 4. Configuración y Uso

### Python

Ejecutar desde la carpeta `practica9`:

```bash
python python/main.py
```

Al ejecutar, el programa realiza las simulaciones para ambas distribuciones y cada N, compila y ejecuta automáticamente la versión Java (si está instalada), compara ambos lenguajes, muestra los resultados por consola y guarda las gráficas y los CSV en `resultados/`.

Opciones disponibles:

| Opción | Por defecto | Descripción |
| :--- | :--- | :--- |
| `--tamanos` | `1000 5000 10000` | Números de candidatos a simular |
| `--semilla` | `12345` | Semilla del LCG |
| `--salida` | `resultados/` | Carpeta de salida |
| `--sin-java` | — | No ejecuta la versión Java |
| `--sin-graficas` | — | No genera las gráficas |

### Java

Compilar y ejecutar desde la carpeta `practica9`:

```bash
javac -encoding UTF-8 -d java -sourcepath java java/Main.java
java -cp java Main
```

Opciones disponibles: `--sizes 1000,5000,10000`, `--seed`, `--output-dir` y `--help`.

### Pruebas

```bash
python -m unittest discover -s python/tests -t python -v
```

## 5. Estructura del proyecto

```
practica9/
├── python/                       # Implementación en Python (MVC)
│   ├── main.py                   #   Punto de entrada
│   ├── model/                    #   Modelo
│   │   ├── lcg.py                #     Generador de uniformes U(0,1)
│   │   ├── aceptacion_rechazo.py #     Distribuciones objetivo y algoritmo de Von Neumann
│   │   └── comparacion.py        #     Comparación Python vs Java
│   ├── controller/               #   Controlador
│   │   └── practica_controller.py #    Orquesta las simulaciones y la versión Java
│   ├── view/                     #   Vista
│   │   ├── consola.py            #     Salida por consola
│   │   ├── graficas.py           #     Dispersión, histogramas y eficiencia
│   │   └── reportes.py           #     Exportación a CSV con Pandas
│   └── tests/                    #   Pruebas automatizadas
├── java/                         # Implementación en Java (MVC)
│   ├── Main.java                 #   Punto de entrada
│   ├── modelo/                   #   LCG, Distribucion y AceptacionRechazo
│   ├── controlador/              #   PracticaController
│   └── vista/                    #   Consola y ReporteCsv
├── resultados/                   # Gráficas y CSV generados al ejecutar
├── APE9_BryanTroya.pdf           # Informe de la práctica
├── requirements.txt              # Dependencias del proyecto
├── .gitignore                    # Archivos ignorados por Git
└── README.md                     # Este archivo
```

## 6. Información adicional

### Características clave

- Patrón **MVC** separado en Python y en Java.
- Algoritmo general `U ≤ f(X) / (M·g(X))`, aplicado a `f(x) = 2x` y a `f(x) = 3x²`.
- Cada simulación parte de la misma semilla, por lo que los resultados son reproducibles.
- Comparación automática Python vs Java candidato a candidato.
- Gráficas de candidatos aceptados/rechazados, histograma con la curva teórica y eficiencia por N.

### Licencia

Proyecto académico para la materia de **Simulación**. Uso educativo.
