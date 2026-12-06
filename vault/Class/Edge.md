---
type: Edge
namespace: Autodesk.Revit.DB
version: 2026
members: 17
tags: [revit-api, class]
---

# Edge

`Autodesk.Revit.DB.Edge` · Revit 2026 · 17 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AsCurve | — | `public Curve AsCurve ()` |
| Method | AsCurveFollowingFace | — | `public Curve AsCurveFollowingFace ( Face faceForDir )` |
| Method | ComputeDerivatives | — | `public Transform ComputeDerivatives ( double parameter )` |
| Method | Evaluate | — | `public XYZ Evaluate ( double param )` |
| Method | EvaluateOnFace | — | `public UV EvaluateOnFace ( double param , Face face )` |
| Method | GetCurveUV | — | `` |
| Method | GetCurveUV(Int32) | — | `public CurveUV GetCurveUV ( int index )` |
| Method | GetCurveUV(Int32, Transform2D) | — | `public CurveUV GetCurveUV ( int index , Transform2D transform )` |
| Method | GetEndPointReference | — | `public Reference GetEndPointReference ( int index )` |
| Method | GetFace | — | `public Face GetFace ( int index )` |
| Method | IsFlippedOnFace | — | `` |
| Method | IsFlippedOnFace(Face) | — | `public bool IsFlippedOnFace ( Face face )` |
| Method | IsFlippedOnFace(Int32) | — | `public bool IsFlippedOnFace ( int index )` |
| Method | Tessellate | — | `public IList < XYZ > Tessellate ()` |
| Method | TessellateOnFace | — | `public IList < UV > TessellateOnFace ( Face face )` |
| Property | ApproximateLength | — | `public double ApproximateLength { get ; }` |
| Property | Reference | — | `public Reference Reference { get ; }` |