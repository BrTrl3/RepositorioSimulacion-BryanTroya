# Práctica 3 - Simulación de un Sistema de Líneas de Espera M/M/1

**Materia:** Simulación
**Autor:** Bryan Troya

## 1. Descripción del proyecto

Este proyecto simula un sistema de líneas de espera con un único servidor, modelado con la teoría de colas **M/M/1**: los tiempos entre llegadas y los tiempos de servicio son exponenciales y los clientes se atienden en orden de llegada (FIFO).

La aplicación usa **SimPy** para simular los eventos, calcula las métricas teóricas y las compara con las obtenidas en la simulación. Los resultados se presentan en una interfaz web local hecha con **Streamlit**.

Se trabajan los tres escenarios de la guía:

| Escenario | λ | μ | ρ = λ/μ | Característica |
| :--- | :---: | :---: | :---: | :--- |
| 1 | 2.0 | 3.0 | 0.667 | Sistema estable |
| 2 | 2.5 | 3.0 | 0.833 | Mayor utilización |
| 3 | 2.9 | 3.0 | 0.967 | Cerca de la saturación |

## 2. Tecnologías utilizadas

| Tecnología | Versión | Uso |
| :--- | :--- | :--- |
| Python | 3.10+ | Lenguaje principal |
| SimPy | 4.1+ | Simulación de eventos discretos |
| NumPy | 1.24+ | Variables aleatorias exponenciales y cálculos |
| Matplotlib | 3.7+ | Gráficas |
| Streamlit | 1.65+ | Interfaz web local |
| unittest | estándar | Pruebas automatizadas |

> El proyecto sigue el patrón de arquitectura **MVC** (Modelo - Vista - Controlador).

## 3. Instalación

1. Clonar el repositorio:

```bash
git clone https://github.com/BrTrl3/RepositorioSimulacion-BryanTroya.git
cd RepositorioSimulacion-BryanTroya/practica3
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

Iniciar la aplicación desde la carpeta `practica3`:

```bash
streamlit run app.py
```

Streamlit muestra una dirección local (normalmente `http://localhost:8501`) que se abre en el navegador. La primera vez puede pedir un correo electrónico en la terminal: basta con presionar `Enter` para omitirlo. Para detener la aplicación se presiona `Ctrl + C` en la terminal.

En la barra lateral se configura la simulación:

| Opción | Por defecto | Descripción |
| :--- | :--- | :--- |
| Escenario a ejecutar | Escenario 1 | Uno de los tres escenarios o la comparación de los tres |
| Cantidad de clientes | `1000` | Clientes generados por ejecución |
| Semilla aleatoria | `42` | Permite repetir los mismos resultados |

Al pulsar **Iniciar simulación** se muestran las métricas principales, la tabla comparativa entre teoría y simulación, las gráficas y los datos de cada cliente.

### Pruebas

```bash
python -m unittest -v
```

## 5. Estructura del proyecto

```
practica3/
├── app.py                        # Punto de entrada de Streamlit
├── model/                        # Modelo (MVC)
│   ├── metrics.py                #   Métricas teóricas y validación de tasas
│   └── queue_model.py            #   Simulación de la cola con SimPy
├── controller/                   # Controlador (MVC)
│   └── simulation_controller.py  #   Escenarios, validación y tabla comparativa
├── view/                         # Vista (MVC)
│   └── dashboard.py              #   Controles, tablas y gráficas
├── tests/                        # Pruebas automatizadas
├── APE 3-Bryan-Troya.pdf         # Informe de la práctica
├── requirements.txt              # Dependencias del proyecto
├── .gitignore                    # Archivos ignorados por Git
└── README.md                     # Este archivo
```

## 6. Información adicional

### Características clave

- Patrón **MVC**: el modelo no depende de Streamlit y la vista no realiza la simulación.
- Cálculo de las métricas teóricas ρ, L, Lq, W y Wq, válidas cuando λ < μ.
- Resultados reproducibles mediante la semilla.
- Gráficas de la evolución de la cola, los tiempos de espera y la comparación entre escenarios.

### Uso de inteligencia artificial

Se utilizó [OpenCode](https://opencode.ai) como apoyo en la estructuración, la implementación, las pruebas y la redacción de este documento.

### Licencia

Proyecto académico para la materia de **Simulación**. Uso educativo.
