---
type: CircuitNamingScheme
namespace: Autodesk.Revit.DB.Electrical
version: 2026
members: 5
tags: [revit-api, class]
---

# CircuitNamingScheme

`Autodesk.Revit.DB.Electrical.CircuitNamingScheme` · Revit 2026 · 5 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `public static CircuitNamingScheme Create ( Document document , string name , IList < TableCellCombinedParameterData > data )` |
| Method | GetCombinedParameters | — | `public IList < TableCellCombinedParameterData > GetCombinedParameters ()` |
| Method | IsNameUnique | — | `public static bool IsNameUnique ( Document aDocument , string name )` |
| Method | IsValidCombinedParameters | — | `public static bool IsValidCombinedParameters ( Document aDocument , IList < TableCellCombinedParameterData > data )` |
| Method | SetCombinedParameters | — | `public void SetCombinedParameters ( IList < TableCellCombinedParameterData > data )` |