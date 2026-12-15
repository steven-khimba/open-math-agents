import Std
/-! Exact 4-full sum exclusion by modular prefilters. Each table is rechecked
on its entire input. The table constructor is not part of the mathematical
soundness argument. All final comparisons are on arbitrary precision naturals. -/
namespace Erdos939.FastPairs

def q : Nat := 67108859
def t : Nat := 33554393

structure Entry where
  x : Nat
  r : Nat
  s : Nat
deriving Inhabited

def entry (a : Nat) : Entry := ⟨a, a%q, a%t⟩

def makeMask (m : Nat) (ev : Array Nat) : ByteArray :=
  ev.foldl (fun b n =>
    let k := n % m
    let i := k / 8
    let w := b.get! i ||| ((1:UInt8) <<< (k%8).toUInt8)
    b.set! i w) (ByteArray.mk (Array.replicate (m / 8 + 1) 0))

@[inline] def hit (b : ByteArray) (i : Nat) : Bool :=
  ((b.get! (i/8)) &&& ((1:UInt8) <<< (i%8).toUInt8)) != 0

structure Index where
  first : ByteArray
  second : ByteArray
  exact : Std.HashSet Nat

def mkIndex (ev : Array Nat) : Index :=
  ⟨makeMask q ev, makeMask t ev, Std.HashSet.ofList ev.toList⟩

def covers (idx : Index) (z : Nat) : Bool :=
  hit idx.first (z % q) && hit idx.second (z % t) && idx.exact.contains z

@[inline] def key (add : Bool) (m x y : Nat) : Nat :=
  (if add then x+y else x+m-y) % m

@[inline] def clean (idx : Index) (add : Bool) (a b : Entry) : Bool :=
  !(hit idx.first (key add q a.r b.r)) ||
  !(hit idx.second (key add t a.s b.s)) ||
  !(idx.exact.contains (if add then a.x+b.x else a.x-b.x)) ||
  a.x.gcd b.x != 1

def bucket (odds : Array Nat) (r : Nat) : Array Entry :=
  (odds.filter (fun x => x%16 == r)).map entry

def row (idx : Index) (odds : Array Nat) (r : Nat) : Bool :=
  let xs := bucket odds r
  let ys := bucket odds (16-r)
  xs.all fun a =>
    xs.all (fun b => clean idx false a b) &&
    (r >= 8 || ys.all fun b => clean idx true a b)

def run (xs : List Nat) : Bool :=
  let all := (Std.HashSet.ofList xs).toArray
  let ev := all.filter fun x => x%2 == 0
  let odds := all.filter fun x => x%2 == 1
  let idx := mkIndex ev
  ev.all (covers idx) && (List.range 16).all (row idx odds)

end Erdos939.FastPairs
