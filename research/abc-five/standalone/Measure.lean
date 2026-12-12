import Lean
import OAI.NumberTheory.ABC.Main

open Lean Elab Command
set_option maxHeartbeats 0 in
run_cmd
  let env ← getEnv
  let mut todo := [``OAI.NumberTheory.ABC.abc.variants.lt_constant_mul]
  let mut visited : NameSet := {}
  let mut records := #[]
  repeat
    let name :: rest := todo | break
    todo := rest
    if visited.contains name then continue
    visited := visited.insert name
    let some idx := env.getModuleIdxFor? name | continue
    let mod := env.header.moduleNames[idx.toNat]!
    unless (`OAI).isPrefixOf mod do continue
    let some info := env.find? name | throwError "missing {name}"
    todo := info.type.getUsedConstants.toList ++ todo
    if let some val := info.value? (allowOpaque := true) then
      todo := val.getUsedConstants.toList ++ todo
    let pos ← findDeclarationRanges? name
    let loc := match pos with
      | some r => s!"{r.range.pos.line}:{r.range.pos.column}-{r.range.endPos.line}:{r.range.endPos.column}"
      | none => "-"
    records := records.push s!"{mod}\t{loc}\t{name}"
  IO.FS.writeFile "dependencies.tsv" (String.intercalate "\n" records.toList ++ "\n")
  logInfo m!"OpenAI constants: {records.size}"
