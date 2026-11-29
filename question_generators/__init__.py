"""
Dynamic Parameterisation Generators Package
Each submodule corresponds to a question bank in data/banks/*.json.
"""

from .stage4_data import GENERATORS as _stage4_data_generators
from .stage4_geometry import GENERATORS as _stage4_geometry_generators
from .stage4_measurement import GENERATORS as _stage4_measurement_generators
from .stage4_algebra import GENERATORS as _stage4_algebra_generators
from .stage4_integers import GENERATORS as _stage4_integers_generators
from .stage4_fdp import GENERATORS as _stage4_fdp_generators
from .stage4_ratios import GENERATORS as _stage4_ratios_generators
from .stage4_indices_pythagoras import GENERATORS as _stage4_indices_pythagoras_generators
from .stage4_probability import GENERATORS as _stage4_probability_generators
from .fallbacks import GENERATORS as _fallbacks_generators

_GENERATOR_MODULES = (
    _stage4_data_generators,
    _stage4_geometry_generators,
    _stage4_measurement_generators,
    _stage4_algebra_generators,
    _stage4_integers_generators,
    _stage4_fdp_generators,
    _stage4_ratios_generators,
    _stage4_indices_pythagoras_generators,
    _stage4_probability_generators,
    _fallbacks_generators,
)

REGISTRY = {}
for _mod_map in _GENERATOR_MODULES:
    for _qid, _fn in _mod_map.items():
        if _qid in REGISTRY:
            raise ValueError(f"Duplicate question generator registered for {_qid!r}")
        REGISTRY[_qid] = _fn

# Questions whose static diagram stays valid even after Sin-Bin number regeneration
KEEP_DIAGRAM_ON_REGEN = {"alg_350"}


def parameterise_question(q_data, force_regenerate=False):
    """
    Returns a fresh copy of q_data with dynamically generated numbers and
    recomputed answers.
    - If a question has a static diagram (`q.get("image")`) and `force_regenerate` is False,
      it preserves the original JSON values so the text matches the diagram.
    - If `force_regenerate` is True (e.g. after a Sin-Bin focus-loss offence),
      it randomises the numbers and clears `q["image"]` so any screenshot is invalidated.
    """
    q = dict(q_data)
    qid = q.get("id", "")
    has_diagram = bool(q.get("image"))

    if has_diagram and not force_regenerate:
        return q

    if force_regenerate and has_diagram and qid not in KEEP_DIAGRAM_ON_REGEN:
        q["image"] = None
        for cache_key in ("_cached_surface", "_cached_scaled_img", "_cached_scaled_src"):
            q.pop(cache_key, None)

    generator = REGISTRY.get(qid)
    if generator is not None:
        generator(q)

    return q
