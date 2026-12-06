---
type: BRepBuilderSurfaceGeometry
namespace: Autodesk.Revit.DB
version: 2026
members: 6
tags: [revit-api, class]
---

# BRepBuilderSurfaceGeometry

`Autodesk.Revit.DB.BRepBuilderSurfaceGeometry` · Revit 2026 · 6 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `public static BRepBuilderSurfaceGeometry Create ( Surface surface , BoundingBoxUV surfaceEnvelope )` |
| Method | CreateNURBSSurface | — | `` |
| Method | CreateNURBSSurface(Int32, Int32, IList<Double>, IList<Double>, IList<XYZ>, Boolean, BoundingBoxUV) | — | `public static BRepBuilderSurfaceGeometry CreateNURBSSurface ( int degreeU , int degreeV , IList < double > knotsU , IList < double > knotsV , IList < XYZ > controlPoints , bool bReverseOrientation , BoundingBoxUV surface` |
| Method | CreateNURBSSurface(Int32, Int32, IList<Double>, IList<Double>, IList<XYZ>, IList<Double>, Boolean, BoundingBoxUV) | — | `public static BRepBuilderSurfaceGeometry CreateNURBSSurface ( int degreeU , int degreeV , IList < double > knotsU , IList < double > knotsV , IList < XYZ > controlPoints , IList < double > weights , bool bReverseOrientat` |
| Method | Dispose | — | `public void Dispose ()` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |