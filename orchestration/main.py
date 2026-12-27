"""
Main entry point for auto.ir instrument control.

Architecture:
    src/experiments/setup.py  — Instruments dataclass + initialize()
    api/                      — high-level scientist-facing experiment classes
    main.py                   — CLI + experiment recipes composed from api/ verbs

Usage:
    python main.py adsorption            # Run adsorption with real hardware
    python main.py adsorption-ref        # Run adsorption reference with real hardware
    python main.py --mock adsorption     # Run adsorption with mock hardware
"""

import argparse

from src.datalog import get_logger, configure_logging
from src.experiments.setup import initialize, Instruments
from api.adsorption import Adsorption


logger = get_logger(__name__)


def run_adsorption_experiment(inst: Instruments):
    """[pressure_limits_torr]-{single:8.3, dual:[1.6, 6.7]}"""
    
    ads = Adsorption(inst)
    inst.session.new_experiment()
    success = False
    
    try:
        ads.clean_surface(evac_temp=500,
                          evac_time=0.25,
                          enable_ms=False,
                          chiller=True)
        
        ads.oxidize_surface(pressure=3.9,
                            temp=500,
                            time=1.8,
                            evac_temp=500,
                            evac_time=0.5)
        
        ads.monitor_adsorption(adsorbate="13CO",
                               pressure=5.0,
                               temp=45,
                               repeat=[10, 5, 15, 100],
                               delay=[60, 300, 600, 1800])
        success = True
    
    finally:
        ads.finalize(success=success)

def run_adsorption_reference(inst: Instruments):
    """[pressure_limits_torr]-{single:8.3, dual:[1.6, 6.7]}"""
    
    ads = Adsorption(inst)
    inst.session.new_experiment(is_reference=True)
    success = False
    
    try:
        ads.clean_surface(evac_temp=450,
                          evac_time=2.0,
                          enable_ms=False,
                          chiller=False)
        
        ads.oxidize_surface(pressure=5.0,
                            temp=450,
                            time=2.0,
                            evac_temp=450,
                            evac_time=0.5)
                
        ads.monitor_adsorption(adsorbate="13CO",
                               pressure=0.84,
                               temp=45,
                               repeat=[10, 5, 15, 100],
                               delay=[60, 300, 600, 1800])
        success = True
    
    finally:
        ads.finalize(success=success)

def main():
    configure_logging()

    parser = argparse.ArgumentParser(description="auto.ir instrument control")
    parser.add_argument("--mock", action="store_true", help="Use mock hardware for testing")
    parser.add_argument("experiment", choices=EXPERIMENTS.keys(),
                        help="Experiment to run")
    args = parser.parse_args()

    inst = initialize(mock=args.mock)
    try:
        EXPERIMENTS[args.experiment](inst)
    finally:
        if not inst.mock:
            inst.devices.disconnect()


if __name__ == "__main__":
    EXPERIMENTS = {
        "adsorption": run_adsorption_experiment,
        "adsorption-ref": run_adsorption_reference,
    }
    main()
