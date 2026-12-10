import Row6Checker

/-!
# Low-memory composition prototype for the archived Row6 checker

This isolates the first `A` and `K` constructors reached by the archived
5-squared certificate.  The two large subcertificates remain abstract: their
cut-state equalities are the hypotheses.  Consequently Lean reduces only the
local guards and combines the child equalities; it never normalises the whole
certificate tree.
-/

namespace Row6CompositionPrototype

open Row6

def Pc5e2 : Params := ⟨5, 2, 2 ^ 43⟩

/-- The archived root is `.A 3 [] ...` and `run` starts at this exact state.
The constructor's interval is empty, so its local guards reduce without
looking into the abstract child certificate. -/
theorem compose_root_A (t : Cert)
    (ht : check Pc5e2 t [] 2 26 25 3 = true) :
    check Pc5e2 (.A 3 [] t) [] 2 26 25 3 = true := by
  change (decide (3 ≤ 3) && candOk Pc5e2 [] 2 3 3 [] &&
    check Pc5e2 t [] 2 26 25 3) = true
  have hcand : candOk Pc5e2 [] 2 3 3 [] = true := by decide
  rw [hcand, ht]
  decide

/-- The next archived node is `.K [] 0 2 t1 t2`.  These are its exact two
reached states: including `L = 3` gives `[3], 2, 104, 75, 4`; excluding it
gives `[], 2, 26, 25, 4`. -/
theorem compose_root_K (t1 t2 : Cert)
    (h1 : check Pc5e2 t1 [3] 2 104 75 4 = true)
    (h2 : check Pc5e2 t2 [] 2 26 25 4 = true) :
    check Pc5e2 (.K [] 0 2 t1 t2) [] 2 26 25 3 = true := by
  change (true && true && true &&
    check Pc5e2 t1 [3] 2 104 75 4 &&
    check Pc5e2 t2 [] 2 26 25 4) = true
  rw [h1, h2]
  decide

/-- Composition of both reached constructors. -/
theorem compose_first_cut (t1 t2 : Cert)
    (h1 : check Pc5e2 t1 [3] 2 104 75 4 = true)
    (h2 : check Pc5e2 t2 [] 2 26 25 4 = true) :
    check Pc5e2 (.A 3 [] (.K [] 0 2 t1 t2)) [] 2 26 25 3 = true := by
  apply compose_root_A
  exact compose_root_K t1 t2 h1 h2

#print axioms compose_root_A
#print axioms compose_root_K
#print axioms compose_first_cut

end Row6CompositionPrototype
