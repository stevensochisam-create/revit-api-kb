---
type: Curve
namespace: Autodesk.Revit.DB
version: 2026
members: 32
tags: [revit-api, class]
---

# Curve

`Autodesk.Revit.DB.Curve` · Revit 2026 · 32 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Clone | — | `public Curve Clone ()` |
| Method | ComputeClosestPoints | — | `public void ComputeClosestPoints ( Curve otherCurve , bool withinThisCurveBounds , bool withinOtherCurveBounds , bool returnAllCriticalPnts , out IList < ClosestPointsPairBetweenTwoCurves > resultList )` |
| Method | ComputeDerivatives | — | `public Transform ComputeDerivatives ( double parameter , bool normalized )` |
| Method | ComputeNormalizedParameter | — | `public double ComputeNormalizedParameter ( double rawParameter )` |
| Method | ComputeRawParameter | — | `public double ComputeRawParameter ( double normalizedParameter )` |
| Method | CreateOffset | — | `public Curve CreateOffset ( double offsetDist , XYZ referenceVector )` |
| Method | CreateReversed | — | `public Curve CreateReversed ()` |
| Method | CreateTransformed | — | `public Curve CreateTransformed ( Transform transform )` |
| Method | Distance | — | `public double Distance ( XYZ point )` |
| Method | Evaluate | — | `public XYZ Evaluate ( double parameter , bool normalized )` |
| Method | GetEndParameter | — | `public double GetEndParameter ( int index )` |
| Method | GetEndPoint | — | `public XYZ GetEndPoint ( int index )` |
| Method | GetEndPointReference | — | `public Reference GetEndPointReference ( int index )` |
| Method | Intersect | — | `` |
| Method | Intersect(Curve) | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Use the new Curve.Intersect method with CurveIntersectResultOption.Simple. Note also that the updated method h` |
| Method | Intersect(Curve, CurveIntersectResultOption) | — | `public CurveIntersectResult Intersect ( Curve curve , CurveIntersectResultOption option )` |
| Method | Intersect(Curve, IntersectionResultArray) | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Use the new Curve.Intersect method with CurveIntersectResultOption.Detailed. Note also that the updated method` |
| Method | IsInside | — | `` |
| Method | IsInside(Double) | — | `public bool IsInside ( double parameter )` |
| Method | IsInside(Double, Int32) | — | `public bool IsInside ( double parameter , out int end )` |
| Method | MakeBound | — | `public void MakeBound ( double startParameter , double endParameter )` |
| Method | MakeUnbound | — | `public void MakeUnbound ()` |
| Method | Project | — | `public IntersectionResult Project ( XYZ point )` |
| Method | SetGraphicsStyleId | — | `public void SetGraphicsStyleId ( ElementId id )` |
| Method | Tessellate | — | `public IList < XYZ > Tessellate ()` |
| Property | ApproximateLength | — | `public double ApproximateLength { get ; }` |
| Property | IsBound | — | `public bool IsBound { get ; }` |
| Property | IsClosed | — | `public bool IsClosed { get ; }` |
| Property | IsCyclic | — | `public bool IsCyclic { get ; }` |
| Property | Length | — | `public double Length { get ; }` |
| Property | Period | — | `public double Period { get ; }` |
| Property | Reference | — | `public Reference Reference { get ; }` |