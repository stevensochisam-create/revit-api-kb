---
type: RevolvedSurface
namespace: Autodesk.Revit.DB
version: 2026
members: 14
tags: [revit-api, class]
---

# RevolvedSurface

`Autodesk.Revit.DB.RevolvedSurface` · Revit 2026 · 14 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(Frame, Curve) | — | `public static Surface Create ( Frame frameOfReference , Curve profileCurve )` |
| Method | Create(Frame, Curve, Double, Double) | — | `public static Surface Create ( Frame frameOfReference , Curve profileCurve , double startAngle , double endAngle )` |
| Method | Create(XYZ, XYZ, Curve) | — | `public static Surface Create ( XYZ axisBasePoint , XYZ axisDirection , Curve profileCurve )` |
| Method | Create(XYZ, XYZ, Curve, Double, Double) | — | `public static Surface Create ( XYZ axisBasePoint , XYZ axisDirection , Curve profileCurve , double startAngle , double endAngle )` |
| Method | GetProfileCurve | — | `public Curve GetProfileCurve ()` |
| Method | GetProfileCurveInWorldCoordinates | — | `public Curve GetProfileCurveInWorldCoordinates ()` |
| Method | IsValidProfileCurve | — | `` |
| Method | IsValidProfileCurve(Frame, Curve) | — | `public static bool IsValidProfileCurve ( Frame frameOfReference , Curve profileCurve )` |
| Method | IsValidProfileCurve(XYZ, XYZ, Curve) | — | `public static bool IsValidProfileCurve ( XYZ axisBasePoint , XYZ axisDirection , Curve profileCurve )` |
| Property | Axis | — | `public XYZ Axis { get ; }` |
| Property | Origin | — | `public XYZ Origin { get ; }` |
| Property | XDir | — | `public XYZ XDir { get ; }` |
| Property | YDir | — | `public XYZ YDir { get ; }` |