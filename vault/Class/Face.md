---
type: Face
namespace: Autodesk.Revit.DB
version: 2026
members: 29
tags: [revit-api, class]
---

# Face

`Autodesk.Revit.DB.Face` · Revit 2026 · 29 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | ComputeDerivatives | — | `public Transform ComputeDerivatives ( UV point )` |
| Method | ComputeNormal | — | `public XYZ ComputeNormal ( UV point )` |
| Method | ComputeSecondDerivatives | — | `public FaceSecondDerivatives ComputeSecondDerivatives ( UV point )` |
| Method | Evaluate | — | `public XYZ Evaluate ( UV params )` |
| Method | GetBoundingBox | — | `public BoundingBoxUV GetBoundingBox ()` |
| Method | GetEdgesAsCurveLoops | — | `public IList < CurveLoop > GetEdgesAsCurveLoops ()` |
| Method | GetRegions | — | `public IList < Face > GetRegions ()` |
| Method | GetSurface | — | `public Surface GetSurface ()` |
| Method | Intersect | — | `` |
| Method | Intersect(Curve) | — | `public SetComparisonResult Intersect ( Curve curve )` |
| Method | Intersect(Curve, IntersectionResultArray) | — | `public SetComparisonResult Intersect ( Curve curve , out IntersectionResultArray results )` |
| Method | Intersect(Face) | — | `public FaceIntersectionFaceResult Intersect ( Face face )` |
| Method | Intersect(Face, Curve) | — | `public FaceIntersectionFaceResult Intersect ( Face face , out Curve result )` |
| Method | IsInside | — | `` |
| Method | IsInside(UV) | — | `public bool IsInside ( UV point )` |
| Method | IsInside(UV, IntersectionResult) | — | `public bool IsInside ( UV point , out IntersectionResult result )` |
| Method | Project | — | `public IntersectionResult Project ( XYZ point )` |
| Method | Triangulate | — | `` |
| Method | Triangulate | — | `public Mesh Triangulate ()` |
| Method | Triangulate(Double) | — | `public Mesh Triangulate ( double levelOfDetail )` |
| Property | Area | — | `public double Area { get ; }` |
| Property | EdgeLoops | — | `public EdgeArrayArray EdgeLoops { get ; }` |
| Property | HasRegions | — | `public bool HasRegions { get ; }` |
| Property | IsCyclic | — | `public bool this [ int paramIdx ] { get ; }` |
| Property | IsTwoSided | — | `public virtual bool IsTwoSided { get ; }` |
| Property | MaterialElementId | — | `public ElementId MaterialElementId { get ; }` |
| Property | OrientationMatchesSurfaceOrientation | — | `public bool OrientationMatchesSurfaceOrientation { get ; }` |
| Property | Period | — | `public double this [ int paramIdx ] { get ; }` |
| Property | Reference | — | `public Reference Reference { get ; }` |