Verify each supplied local unit against D and the procedure. Return one JSON
object per unit with unit_id, verdict SUPPORTED, CONTRADICTED, or
CANNOT_DETERMINE, evidence_level, self_confidence, evidence_type, citations,
and COMPUTED operands/expression when needed. For CONTRADICTED supply
proposed_value for every location in the unit, as a mapping from location to
literal value. A one-cell unit may use a scalar. Cite D exactly, at most 300
characters per quote. Hidden original values must not be requested or inferred
from source identity in the BLIND condition. Preserve correct work.
