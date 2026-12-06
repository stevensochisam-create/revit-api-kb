---
type: StructuralConnectionType
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 6
tags: [revit-api, class]
---

# StructuralConnectionType

`Autodesk.Revit.DB.Structure.StructuralConnectionType` · Revit 2026 · 6 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `public static StructuralConnectionType Create ( Document doc , StructuralConnectionApplyTo applyTo , string name , ElementId familySymbolId )` |
| Method | GetAllStructuralConnectionTypeIds | — | `public static void GetAllStructuralConnectionTypeIds ( Document cda , out ICollection < ElementId > ids )` |
| Method | GetFamilySymbolId | — | `public ElementId GetFamilySymbolId ()` |
| Method | SetFamilySymbolId | — | `public void SetFamilySymbolId ( ElementId familySymbolId )` |
| Method | ValidFamilySymbolId | — | `public static bool ValidFamilySymbolId ( Document doc , StructuralConnectionApplyTo applyTo , ElementId familySymbolId )` |
| Property | ApplyTo | — | `public StructuralConnectionApplyTo ApplyTo { get ; }` |