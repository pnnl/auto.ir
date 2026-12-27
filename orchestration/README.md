# auto.ir Orchestration

`orchestration/` is the control layer of the auto.ir instrument. It runs experiment protocols and coordinates the hardware: valves, gas delivery, heating, spectral acquisition and data logging.

## What This Package Does

- Runs the adsorption experiment protocol
- Controls valves, gas delivery, temperature and spectral acquisition
- Talks to instrument adapters (pressure, temperature, mass spec, OPUS, analog I/O, power)
- Writes structured logs and experiment metadata

Dependency flow:

`experiments -> control + datalog -> hardware -> config_loader/physics`

## Safety-Critical Software

This code controls real hardware (valves, pumps, heaters, gas lines). Incorrect sequencing or configuration can create unsafe conditions.

- Validate configuration before running with hardware
- Confirm safe valve states and pressure limits
- Use mock mode when developing or rehearsing workflows

## Repository Layout

- `main.py`: entry point and experiment recipes
- `api/`: high-level experiment steps used by the recipes
- `config/`: YAML configuration (`devices.yaml`, `system.yaml`, `sample.yaml`, `paths.yaml`)
- `src/core/`: config loading and physics utilities
- `src/hardware/`: device adapters
- `src/control/`: actuator and operations controllers
- `src/datalog/`: logging and file I/O
- `src/experiments/`: experiment and session orchestration
- `tests/`: unit and integration tests

## Prerequisites

- Python `>=3.12`
- Device access for hardware mode (serial devices, NI DAQ, OPUS endpoint, networked power devices)

## Setup

Install dependencies with `uv`:

```bash
uv sync
```

Or with `pip`:

```bash
pip install -e .
```

Then fill in the configuration files in `config/`. `sample.yaml` ships with empty fields; enter your sample's details before running. To use a different config folder, set `AUTOIR_CONFIG_DIR`.

## Running

From `orchestration/`:

```bash
python main.py --mock adsorption       # mock hardware
python main.py adsorption              # real hardware
python main.py adsorption-ref          # reference run, real hardware
```

## Testing

```bash
pytest tests/ -v
```
