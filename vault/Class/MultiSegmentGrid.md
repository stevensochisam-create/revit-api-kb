---
type: MultiSegmentGrid
namespace: Autodesk.Revit.DB
version: 2026
members: 7
tags: [revit-api, class]
---

# MultiSegmentGrid

`Autodesk.Revit.DB.MultiSegmentGrid` · Revit 2026 · 7 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AreGridsInSameMultiSegmentGrid | — | `public static bool AreGridsInSameMultiSegmentGrid ( Grid grid1 , Grid grid2 )` |
| Method | Create | — | `public static ElementId Create ( Document document , ElementId typeId , CurveLoop curveLoop , ElementId sketchPlaneId )` |
| Method | GetGridIds | — | `public ICollection < ElementId > GetGridIds ()` |
| Method | GetMultiSegementGridId | — | `public static ElementId GetMultiSegementGridId ( Grid grid )` |
| Method | IsValidCurveLoop | — | `public static bool IsValidCurveLoop ( CurveLoop curveLoop )` |
| Method | IsValidSketchPlaneId | — | `public static bool IsValidSketchPlaneId ( Document document , ElementId elemId )` |
| Property | Text | — | `public string Text { get ; set ; }` |