# Práctica 10 - Generación Computacional de Distribuciones de Probabilidad

**Materia:** Simulación
**Autor:** Bryan Troya

## 1. Descripción del proyecto

Este proyecto genera variables aleatorias de **nueve distribuciones de probabilidad** a partir de una semilla fija, compara sus medidas estadísticas con los valores teóricos y dibuja el histograma de cada una junto a su densidad o función de masa.

Se aplican tres métodos de generación:

| Método | Distribuciones |
| :--- | :--- |
| Transformada inversa | Uniforme, Exponencial y Triangular |
| Generación directa | Erlang (convolución), Normal (Box-Muller) y Johnson SU (SciPy) |
| Aceptación-rechazo | Beta, Gamma y Poisson |

El programa se maneja desde un menú en la terminal y por defecto genera 10 000 valores por distribución con la semilla 42.

## 2. Tecnologías utilizadas

| Tecnología | Versión | Uso |
| :--- | :--- | :--- |
| Python | 3.10+ | Lenguaje principal |
| NumPy | 1.24+ | Números aleatorios y cálculos |
| SciPy | 1.10+ | Densidades, momentos teóricos y Johnson SU |
| Matplotlib | 3.6+ | Histogramas y densidades |
| pytest | 7.0+ | Pruebas automatizadas |

> El proyecto sigue el patrón de arquitectura **MVC** (Modelo - Vista - Controlador).

## 3. Instalación

1. Clonar el repositorio:

```bash
git clone https://github.com/BrTrl3/RepositorioSimulacion-BryanTroya.git
cd RepositorioSimulacion-BryanTroya/practica10/Simulacion_DistribucionesDeProbabilidad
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

> En Ubuntu también se necesita `python3-tk` para que Matplotlib pueda abrir las ventanas: `sudo apt install python3-tk`.

## 4. Configuración y Uso

Ejecutar desde la carpeta `Simulacion_DistribucionesDeProbabilidad`:

```bash
python main.py
```

Opciones del menú:

| Opción | Descripción |
| :---: | :--- |
| 1 | Generar muestras de las nueve distribuciones |
| 2 | Generar muestras de una distribución específica |
| 3 | Ejecutar el algoritmo de aceptación-rechazo |
| 4 | Calcular medidas estadísticas |
| 5 | Mostrar la comparación teórica vs experimental |
| 6 | Generar los nueve gráficos |
| 7 | Visualizar un gráfico individual |
| 8 | Ejecutar la simulación completa |
| 9 | Configurar el tamaño de muestra y la semilla |
| 10 | Salir |

La opción 8 realiza todo el proceso de una sola vez. Los gráficos se guardan en `outputs/graphs/`.

Los parámetros de cada distribución se cambian en `config/settings.py`.

### Pruebas

```bash
python -m pytest -v
```

## 5. Estructura del proyecto

```
practica10/
├── README.md                            # Este archivo
├── APE10_BryanTroya.pdf                 # Informe de la práctica
├── .gitignore                           # Archivos ignorados por Git
└── Simulacion_DistribucionesDeProbabilidad/
    ├── main.py                          # Punto de entrada
    ├── config/
    │   └── settings.py                  # Semilla, tamaño de muestra, parámetros y rutas
    ├── models/                          # Modelo (MVC)
    │   ├── distributions.py             #   Las nueve distribuciones
    │   ├── acceptance_rejection.py      #   Algoritmo de aceptación-rechazo
    │   └── statistics_model.py          #   Medidas estadísticas y errores
    ├── views/                           # Vista (MVC)
    │   ├── terminal_view.py             #   Menú, mensajes y tablas
    │   └── graph_view.py                #   Gráficos con Matplotlib
    ├── controllers/                     # Controlador (MVC)
    │   ├── menu_controller.py           #   Opciones del menú
    │   └── simulation_controller.py     #   Coordinación de la simulación
    ├── tests/                           # Pruebas automatizadas
    ├── outputs/graphs/                  # Gráficos generados
    └── requirements.txt                 # Dependencias del proyecto
```

## 6. Información adicional

### Características clave

- Patrón **MVC** con el modelo, la vista y el controlador separados.
- La misma semilla reproduce exactamente los mismos valores.
- Validación de las entradas del menú y de los parámetros de las distribuciones.
- Verificación numérica de la envolvente en aceptación-rechazo.

### Licencia

Proyecto académico para la materia de **Simulación**. Uso educativo.
