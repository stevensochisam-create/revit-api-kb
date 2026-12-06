---
type: GlobalParametersManager
namespace: Autodesk.Revit.DB
version: 2026
members: 11
tags: [revit-api, class]
---

# GlobalParametersManager

`Autodesk.Revit.DB.GlobalParametersManager` · Revit 2026 · 11 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AreGlobalParametersAllowed | — | `public static bool AreGlobalParametersAllowed ( Document document )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | FindByName | — | `public static ElementId FindByName ( Document document , string name )` |
| Method | GetAllGlobalParameters | — | `public static ISet < ElementId > GetAllGlobalParameters ( Document document )` |
| Method | GetGlobalParametersOrdered | — | `public static IList < ElementId > GetGlobalParametersOrdered ( Document document )` |
| Method | IsUniqueName | — | `public static bool IsUniqueName ( Document document , string name )` |
| Method | IsValidGlobalParameter | — | `public static bool IsValidGlobalParameter ( Document document , ElementId parameterId )` |
| Method | MoveParameterDownOrder | — | `public static bool MoveParameterDownOrder ( Document document , ElementId parameterId )` |
| Method | MoveParameterUpOrder | — | `public static bool MoveParameterUpOrder ( Document document , ElementId parameterId )` |
| Method | SortParameters | — | `public static void SortParameters ( Document document , ParametersOrder order )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |