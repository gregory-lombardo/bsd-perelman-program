# Changelog

## v1.1 (2026-11-27)
- Test of candidate CM forms g for 389a1 at p=11.
- CORRECTION: D=-7, -19, -35 rejected (root number -1, so L=0 forced); v1.0 text suggested D=-35.
- CORRECTION: earlier approximate values (2.79 for D=-8, 1.26 for D=-39) were wrong;
  recomputed: 2.114 and 1.033.
- CORRECTION: the factorisation of L(E,ad0(g),1) into quadratic twists requires a genus
  character; D=-8,-43,-83 are excluded. Only D=-39=(-3)*13 remains:
  L(E,ad0(g),1) = L(E_-39,1) L(E_-3,1) L(E_13,1) ~ 1.033 x 4.19 x 5.52 (numerical, non-zero).
- Numerical only; exact confirmation with PARI/Sage and a check of the Darmon-Rotger
  hypotheses (level 39, ordinarity at 11) are still to do. kappa_11 is NOT computed.

### Known issues carried over from v1.0 (not modified in v1.0 files)
- In `BSD_Lean_Formalization.lean`, `Classical.choice inferInstance` in
  `darmonRotger_conjecture` is not expected to compile (no `Nonempty` instance for
  `SelmerGroup`). The Lean file has not been compiled; claims of "compiles without error"
  are not established.

## v1.0 (2026-11-27)
- Initial program note (FR + EN), Lean skeleton, SHA256 list.
