
Trabajo práctico de **Green Software** enfocado en la medición del consumo energético y las emisiones de CO2 asociadas a la ejecución de código, utilizando la librería [CodeCarbon].

El script ejecuta cuatro cargas de trabajo computacionalmente intensivas y mide, para cada una, cuánta energía consume y cuánto CO2 equivalente genera, mostrando todo en consola y en un reporte final con equivalencias fáciles de interpretar.

---

## 📋 Índice

- [¿Qué mide este proyecto?](#-qué-mide-este-proyecto)
- [Cargas de trabajo](#-cargas-de-trabajo)
- [Instalación](#-instalación)
- [Uso](#-uso)
- [Ejemplo de salida](#-ejemplo-de-salida)
- [Resultados generados](#-resultados-generados)
- [Sobre CodeCarbon](#-sobre-codecarbon)

---

## 🌍 ¿Qué mide este proyecto?

**CodeCarbon** estima el consumo eléctrico de un proceso (CPU, RAM y GPU si está disponible) durante su ejecución, y lo traduce a emisiones de CO2 equivalente según la intensidad de carbono de la matriz energética del país/región donde corre el proceso.

Este TP usa esa librería para:

- Medir la huella de carbono de tareas de cómputo típicas (álgebra lineal, búsqueda de primos, ordenamiento, criptografía).
- Comparar el impacto energético relativo entre distintos tipos de algoritmos.
- Exportar los resultados a CSV para su análisis posterior.
- Presentar los resultados en equivalencias cotidianas (km recorridos en auto, cargas de celular, días de absorción de un árbol).

## ⚙️ Cargas de trabajo

| Tarea | Descripción | Tipo de carga |
|---|---|---|
| 🔢 Multiplicación de matrices | Multiplica matrices cuadradas de 120x120 en bucle | CPU intensiva (aritmética) |
| 🔍 Números primos | Criba de Eratóstenes con rangos crecientes | CPU intensiva (iterativa) |
| 📊 Ordenamiento | Genera y ordena listas de 200.000 enteros aleatorios | Memoria + CPU |
| 🔐 Hashing SHA-256 | Calcula hashes criptográficos en lote | CPU intensiva (criptografía) |

Cada tarea corre durante un tiempo configurable (90 segundos por defecto), totalizando aproximadamente **6 minutos** de ejecución.

## 📦 Instalación

```bash
# Clonar el repositorio
git clone https://github.com/Maria517-coder/green-software-huella-carbono.git
cd green-software-huella-carbono

# (Opcional pero recomendado) crear un entorno virtual
python -m venv .venv
.venv\Scripts\activate      # Windows
# source .venv/bin/activate # Linux/Mac

# Instalar dependencias
pip install codecarbon
```

## ▶️ Uso

```bash
python huella_de_carbono.py
```

El script va a mostrar en consola, en tiempo real:

- Una cabecera con la configuración del experimento.
- Una barra de progreso por cada tarea en ejecución.
- Un resumen de emisiones y energía al finalizar cada tarea.
- Un reporte final consolidado con el total de emisiones, energía consumida y equivalencias.

> 💡 Podés ajustar la duración de cada tarea modificando `CONFIG["duration_per_task_sec"]` dentro del script.

## 🖥️ Ejemplo de salida

```
══════════════════════════════════════════════════════════════════════════════
  🌱  TP GREEN SOFTWARE — MEDICIÓN DE HUELLA DE CARBONO
══════════════════════════════════════════════════════════════════════════════
  Librería:  codecarbon
  Proyecto:  TP_Green_Software_Huella_Carbono
  Duración estimada total: ~6 minutos

┌────────────────────────────────────────────────────────────────────────┐
│ ▶ Iniciando tarea: Multiplicación de Matrices                          │
└────────────────────────────────────────────────────────────────────────┘
  Multiplicaciones de matrices ████████████████████████████░░░░░  82.3%

┌────────────────────────────────────────────────────────────────────────┐
│ ✅ Tarea finalizada: Multiplicación de Matrices                        │
└────────────────────────────────────────────────────────────────────────┘
  Emisiones de CO2:                     0.0842 g CO2eq
  Energía consumida:                    0.1730 Wh
  ...

══════════════════════════════════════════════════════════════════════════════
  📊  REPORTE FINAL DE HUELLA DE CARBONO
══════════════════════════════════════════════════════════════════════════════
  Emisiones totales:                    0.000512 kg CO2eq
  Energía total consumida:              0.001120 kWh
  ...
```

## 📁 Resultados generados

Al finalizar la ejecución, se crea automáticamente la carpeta `emissions_output/` con el archivo `emissions.csv`, que contiene el detalle completo de cada medición (timestamp, duración, energía por componente, país, etc.) generado por CodeCarbon. Esta carpeta está excluida del control de versiones vía `.gitignore`, ya que se regenera en cada ejecución.


## 🔬 Sobre CodeCarbon

[CodeCarbon](https://mlco2.github.io/codecarbon/) es una librería open-source que estima las emisiones de CO2 producidas por la ejecución de código, teniendo en cuenta el consumo de CPU, GPU y RAM, junto con la intensidad de carbono de la red eléctrica local. Es ampliamente utilizada en la comunidad de *Green Software* y *Green AI* para auditar el impacto ambiental de cargas de trabajo computacionales, especialmente en el entrenamiento de modelos de machine learning.

> ⚠️ Los valores de equivalencia (km en auto, cargas de celular, absorción de árboles) mostrados en el reporte final son **estimaciones orientativas** basadas en factores de conversión públicos, no provienen directamente de CodeCarbon.


---

<div align="center">

🌱 TP de Green Software

</div>
