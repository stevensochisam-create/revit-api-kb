---
type: Level
namespace: Autodesk.Revit.DB
version: 2026
members: 8
tags: [revit-api, class]
---

# Level

`Autodesk.Revit.DB.Level` · Revit 2026 · 8 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `public static Level Create ( Document document , double elevation )` |
| Method | FindAssociatedPlanViewId | — | `public ElementId FindAssociatedPlanViewId ()` |
| Method | GetNearestLevelId | — | `` |
| Method | GetNearestLevelId(Document, Double) | — | `public static ElementId GetNearestLevelId ( Document document , double elevation )` |
| Method | GetNearestLevelId(Document, Double, Double) | — | `public static ElementId GetNearestLevelId ( Document document , double elevation , out double offset )` |
| Method | GetPlaneReference | — | `public Reference GetPlaneReference ()` |
| Property | Elevation | — | `public double Elevation { get ; set ; }` |
| Property | ProjectElevation | — | `public double ProjectElevation { get ; }` |