# Repositorio de Prácticas de Simulación

**Materia:** Simulación
**Autor:** Bryan Troya
**Universidad Nacional de Loja**

## Descripción del proyecto

Este repositorio reúne el desarrollo de las **prácticas de la asignatura de Simulación**, implementadas principalmente en **Python** (y en **Java** cuando la guía lo pide) con un enfoque modular, ordenado y documentado, siguiendo la arquitectura **MVC** cuando corresponde.

El objetivo es aplicar los fundamentos teóricos del curso mediante la implementación de modelos matemáticos, simulaciones y análisis de resultados, obteniendo soluciones funcionales, comprensibles y verificables. Las prácticas abarcan modelos probabilísticos, crecimiento poblacional, teoría de colas, simulación basada en agentes, generación de números pseudoaleatorios, su validación estadística, el método Monte Carlo y la generación de variables aleatorias (transformada inversa, generación directa y aceptación-rechazo).

## Tecnologías utilizadas

| Tecnología | Uso |
| :--- | :--- |
| **Python** | Lenguaje principal de todas las prácticas |
| **Java** | Implementación alternativa y comparación de resultados (prácticas 5, 6, 7, 8 y 9) |
| **NumPy** | Cálculos numéricos y generación de variables aleatorias |
| **SciPy** | Densidades y valores teóricos de las distribuciones (práctica 10) |
| **Pandas** | Manejo de tablas y exportación de resultados |
| **Matplotlib** | Visualización de resultados mediante gráficas |
| **SimPy** | Simulación de eventos discretos y simulación basada en agentes |
| **Streamlit** | Interfaz web interactiva para visualizar resultados |
| **NetLogo** | Modelado basado en agentes y lectura de resultados exportados |
| **csv** | Exportación de resultados |
| **unittest** y **pytest** | Pruebas automatizadas |

## Instalación

```bash
# Clonar el repositorio
git clone https://github.com/BrTrl3/RepositorioSimulacion-BryanTroya.git

# Acceder al proyecto
cd RepositorioSimulacion-BryanTroya
```

> **Nota:** Cada práctica es independiente y puede tener sus propias dependencias. Se recomienda revisar el `README.md` de cada práctica para ver sus instrucciones específicas de instalación y ejecución.

### Requisito de Java (JDK)

Las prácticas 5, 6, 7, 8 y 9 tienen versión en Java, por lo que necesitan un **JDK 11 o superior** (por ejemplo [Eclipse Temurin](https://adoptium.net/) u [Oracle JDK](https://www.oracle.com/java/technologies/downloads/)) con `java` y `javac` disponibles en el `PATH`. Para comprobarlo:

```bash
java -version
javac -version
```

> **Nota:** El JDK **no se incluye en el repositorio**. La carpeta `oracleJdk-27/` es una instalación local del autor y está en el `.gitignore`; quien descargue el proyecto debe instalar su propio JDK.

## Estructura del proyecto

```
RepositorioSimulacion-BryanTroya/
│
├── README.md            # Este documento
│
├── practica1/           # Práctica 1 (con su propio README)
├── practica2/           # Práctica 2 (con su propio README)
├── practica3/           # Práctica 3 (con su propio README)
├── practica4/           # Práctica 4 (con su propio README)
├── practica5/           # Práctica 5: LCG en Python y Java (con su propio README)
├── practica6/           # Práctica 6: validación estadística del LCG (con su propio README)
├── practica7/           # Práctica 7: estimación de π con Monte Carlo (con su propio README)
├── practica8/           # Práctica 8: Transformada Inversa (con su propio README)
├── practica9/           # Práctica 9: aceptación-rechazo de Von Neumann (con su propio README)
└── practica10/          # Práctica 10: distribuciones de probabilidad (con su propio README)
```

Cada práctica contiene su **código fuente**, sus **dependencias** y su **propia documentación detallada**.

## Contenido

| Práctica | Tema | Documentación |
| :--- | :--- | :--- |
| **Práctica 1** | Modelo de posibilidad de lluvia | [`practica1/README.md`](practica1/README.md) |
| **Práctica 2** | Modelos de crecimiento poblacional | [`practica2/README.md`](practica2/README.md) |
| **Práctica 3** | Simulación de cola M/M/1 | [`practica3/README.md`](practica3/README.md) |
| **Práctica 4** | Simulación del modelo SIR con agentes (Python + SimPy) | [`practica4/README.md`](practica4/README.md) |
| **Práctica 5** | Generador congruencial lineal: implementación MVC en Python y Java, comparación de secuencias, período y cambio de semilla | [`practica5/README.md`](practica5/README.md) |
| **Práctica 6** | Validación estadística de números pseudoaleatorios con Chi-cuadrado y Kolmogorov-Smirnov (Python + Java) | [`practica6/README.md`](practica6/README.md) |
| **Práctica 7** | Estimación de π con el método Monte Carlo usando el LCG: comparación con NumPy, Python vs Java y réplicas con distintas semillas | [`practica7/README.md`](practica7/README.md) |
| **Práctica 8** | Generación de variables exponenciales con el método de la Transformada Inversa (Python + Java) | [`practica8/README.md`](practica8/README.md) |
| **Práctica 9** | Generación de variables aleatorias con el método de aceptación-rechazo de Von Neumann (Python + Java) | [`practica9/README.md`](practica9/README.md) |
| **Práctica 10** | Generación computacional de nueve distribuciones de probabilidad y comparación con sus valores teóricos (Python) | [`practica10/README.md`](practica10/README.md) |

> Para conocer los objetivos, la instalación y la ejecución de cada práctica, consulta el `README.md` correspondiente.

## Información adicional

### Autor

**Bryan Troya**
Estudiante de la Carrera de Computación – Universidad Nacional de Loja
Asignatura: Simulación

### Recomendaciones

- Cada práctica es autónoma: entra a su carpeta y sigue las instrucciones de su propio `README.md`.
- Para las prácticas con dependencias externas, usa un entorno virtual antes de instalar los paquetes.
- Las prácticas con versión en Java requieren un **JDK 11 o superior** con `java` y `javac` en el `PATH`.
- Consulta la documentación específica de cada práctica para obtener detalles sobre su desarrollo e interpretación de resultados.

### Licencia

Proyecto académico para la asignatura de **Simulación**. Uso educativo.
