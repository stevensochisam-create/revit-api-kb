---
type: Floor
namespace: Autodesk.Revit.DB
version: 2026
members: 11
tags: [revit-api, class]
---

# Floor

`Autodesk.Revit.DB.Floor` · Revit 2026 · 11 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(Document, IList<CurveLoop>, ElementId, ElementId) | — | `public static Floor Create ( Document document , IList < CurveLoop > profile , ElementId floorTypeId , ElementId levelId )` |
| Method | Create(Document, IList<CurveLoop>, ElementId, ElementId, Boolean, Line, Double) | — | `public static Floor Create ( Document document , IList < CurveLoop > profile , ElementId floorTypeId , ElementId levelId , bool isStructural , Line slopeArrow , double slope )` |
| Method | GetDefaultFloorType | — | `public static ElementId GetDefaultFloorType ( Document document , bool isFoundation )` |
| Method | GetNormalAtVerticalProjectionPoint | — | `public XYZ GetNormalAtVerticalProjectionPoint ( XYZ modelLocation , FloorFace floorFace )` |
| Method | GetSlabShapeEditor | — | `public SlabShapeEditor GetSlabShapeEditor ()` |
| Method | GetSpanDirectionSymbolIds | — | `public ICollection < ElementId > GetSpanDirectionSymbolIds ()` |
| Method | GetVerticalProjectionPoint | — | `public XYZ GetVerticalProjectionPoint ( XYZ modelLocation , FloorFace floorFace )` |
| Property | FloorType | — | `public FloorType FloorType { get ; set ; }` |
| Property | SketchId | — | `public ElementId SketchId { get ; }` |
| Property | SpanDirectionAngle | — | `public double SpanDirectionAngle { get ; set ; }` |