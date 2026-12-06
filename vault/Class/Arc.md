---
type: Arc
namespace: Autodesk.Revit.DB
version: 2026
members: 9
tags: [revit-api, class]
---

# Arc

`Autodesk.Revit.DB.Arc` · Revit 2026 · 9 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(Plane, Double, Double, Double) | — | `public static Arc Create ( Plane plane , double radius , double startAngle , double endAngle )` |
| Method | Create(XYZ, Double, Double, Double, XYZ, XYZ) | — | `public static Arc Create ( XYZ center , double radius , double startAngle , double endAngle , XYZ xAxis , XYZ yAxis )` |
| Method | Create(XYZ, XYZ, XYZ) | — | `public static Arc Create ( XYZ end0 , XYZ end1 , XYZ pointOnArc )` |
| Property | Center | — | `public XYZ Center { get ; }` |
| Property | Normal | — | `public XYZ Normal { get ; }` |
| Property | Radius | — | `public double Radius { get ; }` |
| Property | XDirection | — | `public XYZ XDirection { get ; }` |
| Property | YDirection | — | `public XYZ YDirection { get ; }` |