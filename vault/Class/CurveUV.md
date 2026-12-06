---
type: CurveUV
namespace: Autodesk.Revit.DB
version: 2026
members: 9
tags: [revit-api, class]
---

# CurveUV

`Autodesk.Revit.DB.CurveUV` · Revit 2026 · 9 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | As3DCurveInXYPlane | — | `public Curve As3DCurveInXYPlane ()` |
| Method | ComputeDerivatives | — | `public IList < UV > ComputeDerivatives ( double parameter , bool normalized )` |
| Method | Create | — | `public static CurveUV Create ( Curve curve3D )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | Evaluate | — | `public UV Evaluate ( double parameter , bool normalized )` |
| Method | GetEndParameter | — | `public double GetEndParameter ( int index )` |
| Method | Transform | — | `public CurveUV Transform ( Transform2D trfUV )` |
| Property | IsBound | — | `public bool IsBound { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |