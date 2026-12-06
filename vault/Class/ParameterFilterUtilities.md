---
type: ParameterFilterUtilities
namespace: Autodesk.Revit.DB
version: 2026
members: 5
tags: [revit-api, class]
---

# ParameterFilterUtilities

`Autodesk.Revit.DB.ParameterFilterUtilities` · Revit 2026 · 5 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | GetAllFilterableCategories | — | `public static ICollection < ElementId > GetAllFilterableCategories ()` |
| Method | GetFilterableParametersInCommon | — | `public static ICollection < ElementId > GetFilterableParametersInCommon ( Document aDoc , ICollection < ElementId > categories )` |
| Method | GetInapplicableParameters | — | `public static IList < ElementId > GetInapplicableParameters ( Document aDoc , ICollection < ElementId > categories , IList < ElementId > parameters )` |
| Method | IsParameterApplicable | — | `public static bool IsParameterApplicable ( Element element , ElementId parameter )` |
| Method | RemoveUnfilterableCategories | — | `public static ICollection < ElementId > RemoveUnfilterableCategories ( ICollection < ElementId > categories )` |