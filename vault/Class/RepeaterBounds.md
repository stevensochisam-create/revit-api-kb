---
type: RepeaterBounds
namespace: Autodesk.Revit.DB
version: 2026
members: 8
tags: [revit-api, class]
---

# RepeaterBounds

`Autodesk.Revit.DB.RepeaterBounds` · Revit 2026 · 8 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AdjustForCyclicalBounds | — | `public RepeaterCoordinates AdjustForCyclicalBounds ( RepeaterCoordinates coordinates )` |
| Method | AreCoordinatesInBounds | — | `public bool AreCoordinatesInBounds ( RepeaterCoordinates coordinates , bool treatCyclicalBoundsAsInfinite )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetLowerBound | — | `public int GetLowerBound ( int dimension )` |
| Method | GetUpperBound | — | `public int GetUpperBound ( int dimension )` |
| Method | IsCyclical | — | `public bool IsCyclical ( int dimension )` |
| Property | DimensionCount | — | `public int DimensionCount { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |