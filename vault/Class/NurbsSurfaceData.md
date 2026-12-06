---
type: NurbsSurfaceData
namespace: Autodesk.Revit.DB
version: 2026
members: 21
tags: [revit-api, class]
---

# NurbsSurfaceData

`Autodesk.Revit.DB.NurbsSurfaceData` · Revit 2026 · 21 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | NurbsSurfaceData | — | `public NurbsSurfaceData ( NurbsSurfaceData other )` |
| Method | Create | — | `public static NurbsSurfaceData Create ( int degreeU , int degreeV , IList < double > knotsU , IList < double > knotsV , IList < XYZ > controlPoints , IList < double > weights , bool bReverseOrientation )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetControlPoint | — | `public XYZ GetControlPoint ( int idx )` |
| Method | GetControlPoints | — | `public IList < XYZ > GetControlPoints ()` |
| Method | GetKnotU | — | `public double GetKnotU ( int idx )` |
| Method | GetKnotV | — | `public double GetKnotV ( int idx )` |
| Method | GetKnotsU | — | `public IList < double > GetKnotsU ()` |
| Method | GetKnotsV | — | `public IList < double > GetKnotsV ()` |
| Method | GetNumberOfControlPoints | — | `public int GetNumberOfControlPoints ()` |
| Method | GetNumberOfKnotsU | — | `public int GetNumberOfKnotsU ()` |
| Method | GetNumberOfKnotsV | — | `public int GetNumberOfKnotsV ()` |
| Method | GetNumberOfWeights | — | `public int GetNumberOfWeights ()` |
| Method | GetWeight | — | `public double GetWeight ( int idx )` |
| Method | GetWeights | — | `public IList < double > GetWeights ()` |
| Method | IsValid | — | `public bool IsValid ()` |
| Property | DegreeU | — | `public int DegreeU { get ; }` |
| Property | DegreeV | — | `public int DegreeV { get ; }` |
| Property | IsRational | — | `public bool IsRational { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | ReverseOrientation | — | `public bool ReverseOrientation { get ; }` |