---
type: SpatialElementGeometryCalculator
namespace: Autodesk.Revit.DB
version: 2026
members: 9
tags: [revit-api, class]
---

# SpatialElementGeometryCalculator

`Autodesk.Revit.DB.SpatialElementGeometryCalculator` · Revit 2026 · 9 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | SpatialElementGeometryCalculator | — | `` |
| Constructor | SpatialElementGeometryCalculator(Document) | — | `public SpatialElementGeometryCalculator ( Document aDoc )` |
| Constructor | SpatialElementGeometryCalculator(Document, SpatialElementBoundaryOptions) | — | `public SpatialElementGeometryCalculator ( Document aDoc , SpatialElementBoundaryOptions options )` |
| Method | CalculateSpatialElementGeometry | — | `public SpatialElementGeometryResults CalculateSpatialElementGeometry ( SpatialElement spatialElement )` |
| Method | CanCalculateGeometry | — | `public static bool CanCalculateGeometry ( SpatialElement spatialElement )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetOptions | — | `public SpatialElementBoundaryOptions GetOptions ()` |
| Method | IsRoomOrSpace | — | `public static bool IsRoomOrSpace ( SpatialElement spatialElement )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |