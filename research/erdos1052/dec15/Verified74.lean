import ParallelPairs
/-! Full bounded verification via Lean's native compiler. The axiom report
explicitly records the native_decide trust boundary. -/
namespace Erdos939.FastPairs
open Erdos939.RunData
set_option maxHeartbeats 0
set_option Elab.async false
theorem verified : run (fourFullCandidates bound74) = true := by
  apply run_of_parallel
  native_decide
#print axioms verified
end Erdos939.FastPairs
