---
type: BuildingPad
namespace: Autodesk.Revit.DB.Architecture
version: 2026
members: 5
tags: [revit-api, class]
---

# BuildingPad

`Autodesk.Revit.DB.Architecture.BuildingPad` · Revit 2026 · 5 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `public static BuildingPad Create ( Document document , ElementId buildingPadTypeId , ElementId levelId , IList < CurveLoop > curveLoops )` |
| Method | GetBoundary | — | `public IList < CurveLoop > GetBoundary ()` |
| Method | SetBoundary | — | `public void SetBoundary ( IList < CurveLoop > curveLoops )` |
| Property | AssociatedTopographySurfaceId | — | `public ElementId AssociatedTopographySurfaceId { get ; }` |
| Property | HostId | — | `public ElementId HostId { get ; }` |