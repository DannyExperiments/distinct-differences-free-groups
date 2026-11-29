import Std

namespace DistinctDifferences

/-- A linear label on word segments. An identical prefix can be erased
    from a difference of two labels. -/
def label (weights : Nat → Int) (letters : List Nat) (start : Nat) : Int :=
  match letters with
  | [] => 0
  | a :: tail => weights start * (a : Int) + label weights tail (start + 1)

theorem label_append (weights : Nat → Int) (prefixWord tail : List Nat) (i : Nat) :
    label weights (prefixWord ++ tail) i =
      label weights prefixWord i + label weights tail (i + prefixWord.length) := by
  induction prefixWord generalizing i with
  | nil => simp [label]
  | cons a pre ih =>
    simp only [List.cons_append, List.length_cons, label, ih]
    have h : i + 1 + pre.length = i + (pre.length + 1) := by omega
    rw [h, Int.add_assoc]

theorem erase_shared_prefix (weights : Nat → Int)
    (p p' x y : List Nat) (sameLength : p.length = p'.length) :
    label weights (p ++ x) 0 - label weights (p ++ y) 0 =
      label weights (p' ++ x) 0 - label weights (p' ++ y) 0 := by
  simp only [label_append, Nat.zero_add, sameLength]
  omega

/-- Algebraic recovery with the two cancellation properties of nonzero
    factors that are used in the variable-depth case. -/
theorem recover_products {F : Type} (product difference : F → F → F)
    (zero a a' b b' d d' delta : F)
    (distribute : ∀ u v w,
      difference (product u v) (product u w) = product u (difference v w))
    (cancelRight : ∀ x y z, z ≠ zero → product x z = product y z → x = y)
    (cancelLeft : ∀ x y z, x ≠ zero → product x y = product x z → y = z)
    (hA : a ≠ zero) (hDelta : delta ≠ zero)
    (hab : product a b = product a' b')
    (had : product a d = product a' d')
    (hd : difference b d = delta) (hd' : difference b' d' = delta) :
    a = a' ∧ b = b' ∧ d = d' := by
  have h : product a delta = product a' delta := by
    calc
      product a delta = difference (product a b) (product a d) := by
        rw [distribute, hd]
      _ = difference (product a' b') (product a' d') := by rw [hab, had]
      _ = product a' delta := by rw [distribute, hd']
  have ha := cancelRight a a' delta hDelta h
  refine ⟨ha, cancelLeft a b b' hA ?_, cancelLeft a d d' hA ?_⟩
  · simpa only [← ha] using hab
  · simpa only [← ha] using had

#print axioms label_append
#print axioms erase_shared_prefix
#print axioms recover_products

end DistinctDifferences
