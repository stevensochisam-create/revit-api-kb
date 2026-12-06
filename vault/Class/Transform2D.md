---
type: Transform2D
namespace: Autodesk.Revit.DB
version: 2026
members: 25
tags: [revit-api, class]
---

# Transform2D

`Autodesk.Revit.DB.Transform2D` · Revit 2026 · 25 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | Transform2D | — | `` |
| Constructor | Transform2D(Transform2D) | — | `public Transform2D ( Transform2D other )` |
| Constructor | Transform2D(UV, UV, UV) | — | `public Transform2D ( UV uVec , UV vVec , UV origin )` |
| Method | AlmostEqual | — | `public bool AlmostEqual ( Transform2D right )` |
| Method | Assign | — | `public void Assign ( Transform2D from )` |
| Method | CreateIdentity | — | `public static Transform2D CreateIdentity ()` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetInverse | — | `public Transform2D GetInverse ()` |
| Method | Multiply | — | `public Transform2D Multiply ( Transform2D right )` |
| Method | OfPoint | — | `public UV OfPoint ( UV point )` |
| Method | OfVector | — | `public UV OfVector ( UV vector )` |
| Method | PostScale | — | `public Transform2D PostScale ( double scale )` |
| Method | PreScale | — | `public Transform2D PreScale ( double scale )` |
| Method | SetToIdentity | — | `public Transform2D SetToIdentity ()` |
| Method | TransformUVDomainIfPossible | — | `public BoundingBoxUV TransformUVDomainIfPossible ( BoundingBoxUV uvDomain )` |
| Property | BasisU | — | `public UV BasisU { get ; set ; }` |
| Property | BasisV | — | `public UV BasisV { get ; set ; }` |
| Property | Determinant | — | `public double Determinant { get ; }` |
| Property | HasReflection | — | `public bool HasReflection { get ; }` |
| Property | IsConformal | — | `public bool IsConformal { get ; }` |
| Property | IsIdentity | — | `public bool IsIdentity { get ; }` |
| Property | IsTranslation | — | `public bool IsTranslation { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | Origin | — | `public UV Origin { get ; set ; }` |
| Property | Scale | — | `public double Scale { get ; }` |