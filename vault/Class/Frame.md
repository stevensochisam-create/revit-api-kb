---
type: Frame
namespace: Autodesk.Revit.DB
version: 2026
members: 14
tags: [revit-api, class]
---

# Frame

`Autodesk.Revit.DB.Frame` · Revit 2026 · 14 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | Frame | — | `` |
| Constructor | Frame | — | `public Frame ()` |
| Constructor | Frame(XYZ, XYZ, XYZ, XYZ) | — | `public Frame ( XYZ origin , XYZ vec1 , XYZ vec2 , XYZ vec3 )` |
| Method | CanDefineRevitGeometry | — | `public static bool CanDefineRevitGeometry ( Frame frameOfReference )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | IsOrthogonal | — | `public bool IsOrthogonal ()` |
| Method | IsOrthonormal | — | `public bool IsOrthonormal ()` |
| Method | IsRightHanded | — | `public bool IsRightHanded ()` |
| Method | Transform | — | `public void Transform ( Transform trf )` |
| Property | BasisX | — | `public XYZ BasisX { get ; set ; }` |
| Property | BasisY | — | `public XYZ BasisY { get ; set ; }` |
| Property | BasisZ | — | `public XYZ BasisZ { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | Origin | — | `public XYZ Origin { get ; set ; }` |