---
type: Plane
namespace: Autodesk.Revit.DB
version: 2026
members: 8
tags: [revit-api, class]
---

# Plane

`Autodesk.Revit.DB.Plane` · Revit 2026 · 8 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `public static Plane Create ( Frame frameOfReference )` |
| Method | CreateByNormalAndOrigin | — | `public static Plane CreateByNormalAndOrigin ( XYZ normal , XYZ origin )` |
| Method | CreateByOriginAndBasis | — | `public static Plane CreateByOriginAndBasis ( XYZ origin , XYZ basisX , XYZ basisY )` |
| Method | CreateByThreePoints | — | `public static Plane CreateByThreePoints ( XYZ point1 , XYZ point2 , XYZ point3 )` |
| Property | Normal | — | `public XYZ Normal { get ; }` |
| Property | Origin | — | `public XYZ Origin { get ; }` |
| Property | XVec | — | `public XYZ XVec { get ; }` |
| Property | YVec | — | `public XYZ YVec { get ; }` |