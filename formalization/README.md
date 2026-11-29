# Partial Lean formalization

`Recovery.lean` proves positional additivity of an integer linear label and the prefix-erasure lemma for two equal-length hidden prefixes. It separately proves product recovery in an abstract algebra from distributivity and cancellation by nonzero factors. The manuscript supplies the finite-field hashing argument, reduced-word cancellation, and the diameter bound.

From this directory run `lake build` with Lean 4.30.0. The three checked statements and their axioms are recorded in [the local receipt](../receipts/lean-axioms.txt).
