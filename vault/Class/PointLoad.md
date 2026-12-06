---
type: PointLoad
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 8
tags: [revit-api, class]
---

# PointLoad

`Autodesk.Revit.DB.Structure.PointLoad` · Revit 2026 · 8 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(Document, ElementId, AnalyticalElementSelector, XYZ, XYZ, PointLoadType) | — | `public static PointLoad Create ( Document document , ElementId hostElemId , AnalyticalElementSelector selector , XYZ forceVector , XYZ momentVector , PointLoadType symbol )` |
| Method | Create(Document, ElementId, XYZ, XYZ, XYZ, PointLoadType) | — | `public static PointLoad Create ( Document document , ElementId hostElemId , XYZ point , XYZ forceVector , XYZ momentVector , PointLoadType symbol )` |
| Method | IsPointInsideHostBoundaries | — | `public static bool IsPointInsideHostBoundaries ( Document pDoc , ElementId hostId , XYZ point )` |
| Method | IsValidHostId | — | `public static bool IsValidHostId ( Document pDoc , ElementId hostId )` |
| Property | ForceVector | — | `public XYZ ForceVector { get ; set ; }` |
| Property | MomentVector | — | `public XYZ MomentVector { get ; set ; }` |
| Property | Point | — | `public XYZ Point { get ; set ; }` |