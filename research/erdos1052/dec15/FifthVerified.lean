import FifthData

namespace Erdos939.Fifth
set_option maxHeartbeats 0
set_option Elab.async false
theorem verified : sweep = true := by native_decide
#print axioms verified
end Erdos939.Fifth
