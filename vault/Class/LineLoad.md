---
type: LineLoad
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 17
tags: [revit-api, class]
---

# LineLoad

`Autodesk.Revit.DB.Structure.LineLoad` · Revit 2026 · 17 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(Document, ElementId, Curve, XYZ, XYZ, LineLoadType) | — | `public static LineLoad Create ( Document document , ElementId hostElemId , Curve curve , XYZ forceVector1 , XYZ momentVector1 , LineLoadType symbol )` |
| Method | Create(Document, ElementId, Int32, XYZ, XYZ, LineLoadType) | — | `public static LineLoad Create ( Document document , ElementId hostElemId , int curveIndex , XYZ forceVector1 , XYZ momentVector1 , LineLoadType symbol )` |
| Method | Create(Document, ElementId, XYZ, XYZ, LineLoadType) | — | `public static LineLoad Create ( Document document , ElementId hostElemId , XYZ forceVector1 , XYZ momentVector1 , LineLoadType symbol )` |
| Method | GetCurve | — | `public Curve GetCurve ()` |
| Method | IsCurveInsideHostBoundaries | — | `public static bool IsCurveInsideHostBoundaries ( Document doc , ElementId hostId , Curve curve )` |
| Method | IsValidHostId | — | `public static bool IsValidHostId ( Document pDoc , ElementId hostId )` |
| Method | SetCurve | — | `public void SetCurve ( Curve curve )` |
| Method | SetPoints | — | `public bool SetPoints ( XYZ startPoint , XYZ endPoint )` |
| Property | EndPoint | — | `public XYZ EndPoint { get ; }` |
| Property | ForceVector1 | — | `public XYZ ForceVector1 { get ; set ; }` |
| Property | ForceVector2 | — | `public XYZ ForceVector2 { get ; set ; }` |
| Property | IsProjected | — | `public bool IsProjected { get ; set ; }` |
| Property | IsUniform | — | `public bool IsUniform { get ; }` |
| Property | MomentVector1 | — | `public XYZ MomentVector1 { get ; set ; }` |
| Property | MomentVector2 | — | `public XYZ MomentVector2 { get ; set ; }` |
| Property | StartPoint | — | `public XYZ StartPoint { get ; }` |