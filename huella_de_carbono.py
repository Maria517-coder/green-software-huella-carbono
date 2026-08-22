"""
================================================================================
 TP - Green Software: Medición de Huella de Carbono con CodeCarbon
================================================================================

Este script ejecuta cuatro cargas de trabajo computacionalmente intensivas
(multiplicación de matrices, cálculo de números primos, ordenamiento de
grandes volúmenes de datos y hashing criptográfico) mientras mide el consumo
energético y las emisiones de CO2 asociadas usando la librería CodeCarbon.

Características demostradas de CodeCarbon:
  - EmissionsTracker con configuración avanzada (proyecto, país, modo de
    tracking, guardado en CSV, nivel de logging, etc.)
  - Medición granular por tarea con start_task() / stop_task()
  - Acceso a datos detallados: energía de CPU/RAM/GPU, duración, tasa de
    emisión, energía total consumida (kWh)
  - Reporte final con equivalencias intuitivas (km en auto, cargas de
    celular, árboles necesarios para compensar, etc.)
  - Exportación automática a CSV (emissions_output/emissions.csv)

Requisitos:
    pip install codecarbon

Duración total aproximada: 6 minutos (configurable en CONFIG).

Autor: TP Green Software
================================================================================
"""

import os
import sys
import time
import math
import random
import hashlib
from datetime import datetime

try:
    from codecarbon import EmissionsTracker
except ImportError:
    print("\n❌ Falta instalar 'codecarbon'. Ejecutá:  pip install codecarbon\n")
    sys.exit(1)


# ==============================================================================
# CONFIGURACIÓN GENERAL
# ==============================================================================

CONFIG = {
    "project_name": "TP_Green_Software_Huella_Carbono",
    "output_dir": "./emissions_output",
    "duration_per_task_sec": 90,   # 4 tareas x 90s = 6 minutos totales
}

# Factores de referencia aproximados para equivalencias (valores orientativos,
# tomados de fuentes públicas como EPA / IEA, pueden variar según región)
KM_POR_KG_CO2_AUTO = 6.1          # km recorridos en auto por 1 kg de CO2
CARGAS_CELULAR_POR_KG_CO2 = 1220  # cargas de celular equivalentes a 1 kg CO2
ARBOLES_ANIO_POR_KG_CO2 = 1 / 21  # un árbol absorbe ~21kg CO2 al año


# ==============================================================================
# UTILIDADES DE CONSOLA (colores ANSI + cajas)
# ==============================================================================

class C:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    GREEN = "\033[92m"
    CYAN = "\033[96m"
    YELLOW = "\033[93m"
    MAGENTA = "\033[95m"
    RED = "\033[91m"
    BLUE = "\033[94m"
    GRAY = "\033[90m"


def box(title, width=78):
    print(f"{C.CYAN}{'═' * width}{C.RESET}")
    print(f"{C.CYAN}{C.BOLD}  {title}{C.RESET}")
    print(f"{C.CYAN}{'═' * width}{C.RESET}")


def subbox(title, width=78):
    print(f"\n{C.BLUE}┌{'─' * (width - 2)}┐{C.RESET}")
    print(f"{C.BLUE}│{C.RESET} {C.BOLD}{title}{C.RESET}")
    print(f"{C.BLUE}└{'─' * (width - 2)}┘{C.RESET}")


def kv(label, value, color=C.GREEN, width=38):
    print(f"  {C.GRAY}{label:<{width}}{C.RESET} {color}{value}{C.RESET}")


def progress_bar(current, total, prefix="", length=40):
    fraction = min(current / total, 1.0)
    filled = int(length * fraction)
    bar = "█" * filled + "░" * (length - filled)
    pct = fraction * 100
    sys.stdout.write(f"\r  {prefix} {C.GREEN}{bar}{C.RESET} {pct:5.1f}%")
    sys.stdout.flush()


def fmt_time(seconds):
    m, s = divmod(int(seconds), 60)
    return f"{m:02d}:{s:02d}"


# ==============================================================================
# CARGAS DE TRABAJO (aquí va el "# Your code here" de la consigna)
# ==============================================================================

def workload_matrix_multiplication(duration_sec):
    """Multiplicación repetida de matrices cuadradas grandes (carga de CPU)."""
    start = time.time()
    size = 120
    ops = 0
    while time.time() - start < duration_sec:
        a = [[random.random() for _ in range(size)] for _ in range(size)]
        b = [[random.random() for _ in range(size)] for _ in range(size)]
        result = [[0.0] * size for _ in range(size)]
        for i in range(size):
            for j in range(size):
                s = 0.0
                for k in range(size):
                    s += a[i][k] * b[k][j]
                result[i][j] = s
        ops += 1
        elapsed = time.time() - start
        progress_bar(elapsed, duration_sec, prefix="Multiplicaciones de matrices")
    print()
    return ops


def workload_prime_numbers(duration_sec):
    """Búsqueda de números primos mediante criba, en tandas crecientes."""
    start = time.time()
    n = 10_000
    total_primos = 0
    while time.time() - start < duration_sec:
        sieve = [True] * (n + 1)
        sieve[0] = sieve[1] = False
        for i in range(2, int(math.sqrt(n)) + 1):
            if sieve[i]:
                for multiple in range(i * i, n + 1, i):
                    sieve[multiple] = False
        total_primos += sum(sieve)
        n += 5_000
        elapsed = time.time() - start
        progress_bar(elapsed, duration_sec, prefix="Criba de Eratóstenes         ")
    print()
    return total_primos


def workload_sorting(duration_sec):
    """Generación y ordenamiento de listas grandes de números aleatorios."""
    start = time.time()
    total_elementos = 0
    while time.time() - start < duration_sec:
        data = [random.randint(0, 10_000_000) for _ in range(200_000)]
        data.sort()
        total_elementos += len(data)
        elapsed = time.time() - start
        progress_bar(elapsed, duration_sec, prefix="Ordenamiento de datos        ")
    print()
    return total_elementos


def workload_hashing(duration_sec):
    """Cálculo intensivo de hashes SHA-256 sobre datos aleatorios."""
    start = time.time()
    total_hashes = 0
    while time.time() - start < duration_sec:
        for _ in range(20_000):
            data = str(random.random()).encode()
            hashlib.sha256(data).hexdigest()
            total_hashes += 1
        elapsed = time.time() - start
        progress_bar(elapsed, duration_sec, prefix="Hashing SHA-256              ")
    print()
    return total_hashes


# ==============================================================================
# REPORTES
# ==============================================================================

def print_intro():
    os.system("")  # habilita ANSI en consola de Windows
    box("🌱  TP GREEN SOFTWARE — MEDICIÓN DE HUELLA DE CARBONO")
    print(f"{C.GRAY}  Librería:  codecarbon")
    print(f"  Proyecto:  {CONFIG['project_name']}")
    print(f"  Inicio:    {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    total_min = (CONFIG["duration_per_task_sec"] * 4) / 60
    print(f"  Duración estimada total: ~{total_min:.0f} minutos{C.RESET}\n")


def print_task_result(name, emissions_value, task_data):
    subbox(f"✅ Tarea finalizada: {name}")
    kv("Emisiones de CO2:", f"{emissions_value * 1000:.4f} g CO2eq", C.GREEN)
    if task_data is not None:
        kv("Energía consumida:", f"{task_data.energy_consumed * 1000:.4f} Wh", C.YELLOW)
        kv("Duración medida:", f"{task_data.duration:.1f} s", C.CYAN)
        kv("Potencia CPU:", f"{task_data.cpu_power:.2f} W", C.MAGENTA)
        kv("Potencia RAM:", f"{task_data.ram_power:.2f} W", C.MAGENTA)


def print_final_report(total_emissions, final_data):
    print()
    box("📊  REPORTE FINAL DE HUELLA DE CARBONO")

    kv("Emisiones totales:", f"{total_emissions:.6f} kg CO2eq", C.GREEN)
    kv("Emisiones totales:", f"{total_emissions * 1000:.2f} g CO2eq", C.GREEN)

    if final_data is not None:
        kv("Energía total consumida:", f"{final_data.energy_consumed:.6f} kWh", C.YELLOW)
        kv("Duración total del experimento:", fmt_time(final_data.duration), C.CYAN)
        kv("País detectado:", f"{final_data.country_name}", C.BLUE)
        kv("Tasa de emisión:", f"{final_data.emissions_rate * 1000:.4f} g CO2/s", C.MAGENTA)
        kv("Energía CPU:", f"{final_data.cpu_energy * 1000:.4f} Wh", C.GRAY)
        kv("Energía RAM:", f"{final_data.ram_energy * 1000:.4f} Wh", C.GRAY)
        if hasattr(final_data, "gpu_energy") and final_data.gpu_energy:
            kv("Energía GPU:", f"{final_data.gpu_energy * 1000:.4f} Wh", C.GRAY)

    subbox("🌍 Equivalencias (valores de referencia orientativos)")
    km = total_emissions * KM_POR_KG_CO2_AUTO
    cargas = total_emissions * CARGAS_CELULAR_POR_KG_CO2
    arbol_dias = total_emissions * ARBOLES_ANIO_POR_KG_CO2 * 365
    kv("Equivalente en auto:", f"{km:.3f} km recorridos", C.GREEN)
    kv("Equivalente en carga de celular:", f"{cargas:.2f} cargas completas", C.YELLOW)
    kv("Absorción de un árbol:", f"{arbol_dias:.2f} días de absorción", C.CYAN)

    print(f"\n{C.CYAN}{'═' * 78}{C.RESET}")
    print(f"{C.GRAY}  📁 Resultados guardados en: "
          f"{os.path.abspath(CONFIG['output_dir'])}/emissions.csv{C.RESET}")
    print(f"{C.CYAN}{'═' * 78}{C.RESET}\n")


# ==============================================================================
# MAIN
# ==============================================================================

def main():
    print_intro()

    os.makedirs(CONFIG["output_dir"], exist_ok=True)

    tracker = EmissionsTracker(
        project_name=CONFIG["project_name"],
        output_dir=CONFIG["output_dir"],
        output_file="emissions.csv",
        log_level="error",
        save_to_file=True,
        tracking_mode="process",
        measure_power_secs=5,
    )

    tracker.start()

    tareas = [
        ("Multiplicación de Matrices", workload_matrix_multiplication),
        ("Cálculo de Números Primos", workload_prime_numbers),
        ("Ordenamiento de Datos", workload_sorting),
        ("Hashing Criptográfico (SHA-256)", workload_hashing),
    ]

    resultados = []

    for nombre, funcion in tareas:
        subbox(f"▶ Iniciando tarea: {nombre}")
        tracker.start_task(nombre)
        resultado_calculo = funcion(CONFIG["duration_per_task_sec"])
        task_emissions_data = tracker.stop_task()

        emisiones_tarea = task_emissions_data.emissions if task_emissions_data else 0.0
        print_task_result(nombre, emisiones_tarea, task_emissions_data)
        resultados.append((nombre, resultado_calculo, emisiones_tarea))

    total_emissions = tracker.stop()
    final_data = tracker.final_emissions_data

    subbox("🔢 Resumen de trabajo realizado por tarea")
    for nombre, resultado, emisiones in resultados:
        kv(nombre + ":", f"{resultado:,} unidades procesadas | "
                          f"{emisiones * 1000:.4f} g CO2eq", C.GREEN)

    print_final_report(total_emissions, final_data)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{C.RED}⚠ Ejecución interrumpida por el usuario.{C.RESET}\n")
        sys.exit(0)