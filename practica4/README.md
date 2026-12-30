# Práctica 4 - Simulación del Modelo SIR con Python y SimPy

**Materia:** Simulación
**Autor:** Bryan Troya

## 1. Descripción del proyecto

Este proyecto implementa el **modelo SIR** (Susceptibles, Infectados y Recuperados) mediante una simulación basada en agentes con **SimPy**.

Cada individuo de la población es un agente. En cada paso, los infectados eligen contactos al azar, pueden contagiar a los susceptibles con probabilidad `beta` y pueden recuperarse con probabilidad `gamma`. Los cambios se aplican de forma simultánea y la población total se mantiene constante (`N = S + I + R`).

El propósito es observar cómo evoluciona una epidemia según los valores de transmisión y recuperación, y exportar los datos para usarlos también en **NetLogo**.

## 2. Tecnologías utilizadas

| Tecnología | Versión | Uso |
| :--- | :--- | :--- |
| Python | 3.10+ | Lenguaje principal |
| SimPy | 4.1+ | Avance de la simulación por pasos |
| NumPy | 1.24+ | Arreglos numéricos para la gráfica |
| Matplotlib | 3.7+ | Gráfica de la evolución del modelo |
| NetLogo | 7.0+ | Modelos complementarios basados en agentes |
| unittest | estándar | Pruebas automatizadas |

## 3. Instalación

1. Clonar el repositorio:

```bash
git clone https://github.com/BrTrl3/RepositorioSimulacion-BryanTroya.git
cd RepositorioSimulacion-BryanTroya/practica4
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

Ejecutar la simulación desde la carpeta `practica4`:

```bash
python main.py
```

El programa muestra un resumen por consola y genera:

| Archivo | Contenido |
| :--- | :--- |
| `datos/resultados_python.csv` | Valores de S, I y R en cada paso, en formato compatible con NetLogo |
| `graficas/sir_evolucion.png` | Curvas de susceptibles, infectados y recuperados |

Opciones disponibles:

| Opción | Por defecto | Descripción |
| :--- | :--- | :--- |
| `--poblacion` | `100` | Cantidad total de agentes |
| `--infectados` | `5` | Infectados iniciales |
| `--beta` | `0.30` | Probabilidad de contagio por contacto |
| `--gamma` | `0.10` | Probabilidad de recuperación por paso |
| `--pasos` | `100` | Cantidad de pasos de la simulación |
| `--contactos` | `1` | Contactos por infectado en cada paso |
| `--semilla` | `42` | Semilla del generador aleatorio |
| `--salida` | `datos/` | Carpeta donde se guarda el CSV |
| `--graficas` | `graficas/` | Carpeta donde se guarda la gráfica |

Ejemplo:

```bash
python main.py --beta 0.5 --gamma 0.2 --semilla 10
```

### NetLogo

Los modelos (`.nlogox`) están en la carpeta `datos/` y necesitan [NetLogo](https://www.netlogo.org/) 7.0 o superior. El archivo `resultados_python.csv` debe estar en esa misma carpeta.

1. Ejecutar `python main.py` para generar el CSV (el repositorio ya incluye uno).
2. Abrir en NetLogo `datos/modelo_sir2_netlogo.nlogo.nlogox`, que muestra S, I y R en tres gráficas. `datos/modelo_sir.nlogox` las muestra en una sola.
3. Presionar **setup** y luego **go** para ejecutar la simulación de NetLogo.
4. Presionar **CARGAR PYTHON** para dibujar los datos de Python sobre las mismas gráficas.

### Pruebas

```bash
python -m unittest discover -s pruebas -v
```

## 5. Estructura del proyecto

```
practica4/
├── main.py                  # Punto de entrada y opciones de línea de comandos
├── config.py                # Valores predeterminados y validación
├── modelo/                  # Lógica del modelo SIR
│   ├── poblacion.py         #   Estados, creación y conteo de la población
│   └── transiciones.py      #   Contagios y recuperaciones por paso
├── simulacion/
│   └── motor.py             # Motor de simulación con SimPy
├── resultados/              # Código que genera las salidas
│   ├── exportador.py        #   Exportación del CSV
│   └── graficas.py          #   Gráfica con Matplotlib
├── pruebas/                 # Pruebas automatizadas
├── datos/                   # CSV generado y modelos de NetLogo
├── graficas/                # Gráfica generada
├── APE 4-Bryan-Troya.pdf    # Informe de la práctica
├── requirements.txt         # Dependencias del proyecto
└── README.md                # Este archivo
```

## 6. Información adicional

### Características clave

- Simulación basada en agentes con actualización simultánea de los estados.
- Parámetros configurables por línea de comandos y validados antes de ejecutar.
- Resultados reproducibles mediante la semilla.
- CSV con las columnas `tiempo,susceptibles,infectados,recuperados`.

### Licencia

Proyecto académico para la materia de **Simulación**. Uso educativo.
