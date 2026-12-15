import FastPairs
namespace Erdos939.RunData
def addPowers (e scale N : Nat) : Nat → Nat → List Nat
  | 0, _ => []
  | fuel + 1, b =>
      let z := scale * b ^ e
      if z < N then z :: addPowers e scale N fuel (b + 1) else []

def bound74 : Nat := 2 ^ 74

def baseFuel74 : Nat → Nat
  | 4 => 2 ^ 19
  | 5 => 2 ^ 15
  | 6 => 2 ^ 13
  | 7 => 2 ^ 11
  | _ => 0

def powerValues (e scale N : Nat) : List Nat :=
  addPowers e scale N (baseFuel74 e) 1

def fourFullCandidates (N : Nat) : List Nat :=
  ((powerValues 7 1 N).flatMap fun x7 =>
    (powerValues 6 x7 N).flatMap fun x6 =>
      (powerValues 5 x6 N).flatMap fun x5 =>
        powerValues 4 x5 N)

end Erdos939.RunData
