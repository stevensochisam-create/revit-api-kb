---
type: Transform1D
namespace: Autodesk.Revit.DB
version: 2026
members: 18
tags: [revit-api, class]
---

# Transform1D

`Autodesk.Revit.DB.Transform1D` · Revit 2026 · 18 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | Transform1D | — | `` |
| Constructor | Transform1D(Double) | — | `public Transform1D ( double scale )` |
| Constructor | Transform1D(Double, Double) | — | `public Transform1D ( double scale , double translation )` |
| Constructor | Transform1D(Transform1D) | — | `public Transform1D ( Transform1D other )` |
| Method | AlmostEqual | — | `public bool AlmostEqual ( Transform1D right )` |
| Method | Assign | — | `public void Assign ( Transform1D from )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetInverse | — | `public Transform1D GetInverse ()` |
| Method | Multiply | — | `public Transform1D Multiply ( Transform1D right )` |
| Method | OfPoint | — | `public double OfPoint ( double point )` |
| Method | OfVector | — | `public double OfVector ( double vector )` |
| Method | SetToIdentity | — | `public Transform1D SetToIdentity ()` |
| Method | TransformParameterDomain | — | `public IList < double > TransformParameterDomain ( double domainStart , double domainEnd )` |
| Property | Determinant | — | `public double Determinant { get ; }` |
| Property | IsIdentity | — | `public bool IsIdentity { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | Scale | — | `public double Scale { get ; set ; }` |
| Property | Translation | — | `public double Translation { get ; set ; }` |