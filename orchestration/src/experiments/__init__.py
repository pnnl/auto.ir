"""Experiment protocol exports for the active architecture."""

__all__ = ["AdsorptionExperiment", "ExperimentSession"]


def __getattr__(name: str):
    if name == "AdsorptionExperiment":
        from .adsorption import AdsorptionExperiment

        return AdsorptionExperiment
    if name == "ExperimentSession":
        from .session import ExperimentSession

        return ExperimentSession
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
