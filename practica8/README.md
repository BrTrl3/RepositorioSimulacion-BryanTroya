# Práctica 8 - Generación de Variables Aleatorias con la Transformada Inversa

**Materia:** Simulación
**Autor:** Bryan Troya

## 1. Descripción del proyecto

Este proyecto implementa el **método de la Transformada Inversa** para generar variables aleatorias con **distribución exponencial** a partir de números uniformes U(0,1):

```
X = F⁻¹(U) = -ln(1 - U) / λ        con U ~ U(0,1) y λ > 0
```

Los números uniformes se obtienen con un generador congruencial lineal (a = 1664525, c = 1013904223, m = 2³², semilla 12345). Con ellos se construye una muestra exponencial, se compara su histograma con la densidad teórica `f(x) = λe^(-λx)`, se contrastan sus medidas estadísticas con las teóricas (`1/λ` y `1/λ²`) y se observa cómo cambia la distribución con λ = 0.5, 1.0 y 2.0.

La práctica se implementa en **Python** y en **Java**.

## 2. Tecnologías utilizadas

| Tecnología | Versión | Uso |
| :--- | :--- | :--- |
| ![Python](https://img.shields.io/badge/Python-3.10+-blue) | 3.10+ | Lenguaje principal |
| ![NumPy](https://img.shields.io/badge/NumPy-1.24+-green) | 1.24+ | Operaciones numéricas |
| ![Pandas](https://img.shields.io/badge/Pandas-2.0+-purple) | 2.0+ | Tablas y archivos CSV |
| ![Matplotlib](https://img.shields.io/badge/Matplotlib-3.7+-orange) | 3.7+ | Histogramas y curvas teóricas |
| Java (JDK) | 11+ | Implementación equivalente |
| unittest | estándar | Pruebas automatizadas |

> El proyecto sigue el patrón de arquitectura **MVC** (Modelo - Vista - Controlador) tanto en Python como en Java.

## 3. Instalación

1. Clonar el repositorio:

```bash
git clone https://github.com/BrTrl3/RepositorioSimulacion-BryanTroya.git
cd RepositorioSimulacion-BryanTroya/practica8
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

Ejecutar desde la carpeta `practica8`:

```bash
python python/main.py
```

Al ejecutar, el programa genera las 10 000 variables uniformes, aplica la Transformada Inversa, compara las medidas experimentales con las teóricas para cada λ, compila y ejecuta automáticamente la versión Java (si está instalada), compara ambos lenguajes y guarda las gráficas y los CSV en `resultados/`.

Opciones disponibles:

| Opción | Por defecto | Descripción |
| :--- | :--- | :--- |
| `--cantidad` | `10000` | Cantidad de valores a generar |
| `--lambda` | `0.5` | Tasa λ de la muestra principal (debe ser > 0) |
| `--salida` | `resultados/` | Carpeta de salida |
| `--sin-java` | — | No ejecuta la versión Java |
| `--sin-graficas` | — | No genera las gráficas |

### Java

Compilar y ejecutar desde la carpeta `practica8`:

```bash
javac -encoding UTF-8 -d java -sourcepath java java/Main.java
java -cp java Main
```

Opciones disponibles: `--count`, `--lambda`, `--output-dir` y `--help`.

### Pruebas

```bash
python -m unittest discover -s python/tests -t python -v
```

## 5. Estructura del proyecto

```
practica8/
├── python/                       # Implementación en Python (MVC)
│   ├── main.py                   #   Punto de entrada
│   ├── model/                    #   Modelo
│   │   ├── lcg.py                #     Generador de uniformes U(0,1)
│   │   ├── transformada.py       #     Transformada Inversa, densidad y estadísticas
│   │   └── comparacion.py        #     Comparación Python vs Java
│   ├── controller/               #   Controlador
│   │   └── practica_controller.py #    Orquesta el modelo y la versión Java
│   ├── view/                     #   Vista
│   │   ├── consola.py            #     Salida por consola
│   │   ├── graficas.py           #     Histogramas y curvas con Matplotlib
│   │   └── reportes.py           #     Exportación a CSV con Pandas
│   └── tests/                    #   Pruebas automatizadas
├── java/                         # Implementación en Java (MVC)
│   ├── Main.java                 #   Punto de entrada
│   ├── modelo/                   #   LCG, TransformadaInversa y Estadisticas
│   ├── controlador/              #   PracticaController
│   └── vista/                    #   Consola y ReporteCsv
├── resultados/                   # Gráficas y CSV generados al ejecutar
├── APE8_BryanTroya.pdf           # Informe de la práctica
├── requirements.txt              # Dependencias del proyecto
├── .gitignore                    # Archivos ignorados por Git
└── README.md                     # Este archivo
```

## 6. Información adicional

### Características clave

- Patrón **MVC** separado en Python y en Java.
- Validación de λ > 0 en ambos lenguajes.
- Las tres tasas (λ = 0.5, 1.0, 2.0) usan la misma muestra uniforme, para que la comparación dependa solo de λ.
- Comparación automática Python vs Java valor a valor.
- Gráficas guardadas automáticamente en `resultados/`.

### Licencia

Proyecto académico para la materia de **Simulación**. Uso educativo.
