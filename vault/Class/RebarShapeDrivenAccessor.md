---
type: RebarShapeDrivenAccessor
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 23
tags: [revit-api, class]
---

# RebarShapeDrivenAccessor

`Autodesk.Revit.DB.Structure.RebarShapeDrivenAccessor` · Revit 2026 · 23 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | ComputeDrivingCurves | — | `public IList < Curve > ComputeDrivingCurves ()` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | FlipRebarSet | — | `public void FlipRebarSet ()` |
| Method | GetBarPositionTransform | — | `public Transform GetBarPositionTransform ( int barPositionIndex )` |
| Method | GetDistributionPath | — | `public Line GetDistributionPath ()` |
| Method | ScaleToBox | — | `public void ScaleToBox ( XYZ origin , XYZ xVec , XYZ yVec )` |
| Method | ScaleToBoxFor3D | — | `public void ScaleToBoxFor3D ( XYZ origin , XYZ xVec , XYZ yVec , double height )` |
| Method | SetLayoutAsFixedNumber | — | `public void SetLayoutAsFixedNumber ( int numberOfBarPositions , double arrayLength , bool barsOnNormalSide , bool includeFirstBar , bool includeLastBar )` |
| Method | SetLayoutAsMaximumSpacing | — | `public void SetLayoutAsMaximumSpacing ( double spacing , double arrayLength , bool barsOnNormalSide , bool includeFirstBar , bool includeLastBar )` |
| Method | SetLayoutAsMinimumClearSpacing | — | `public void SetLayoutAsMinimumClearSpacing ( double spacing , double arrayLength , bool barsOnNormalSide , bool includeFirstBar , bool includeLastBar )` |
| Method | SetLayoutAsNumberWithSpacing | — | `public void SetLayoutAsNumberWithSpacing ( int numberOfBarPositions , double spacing , bool barsOnNormalSide , bool includeFirstBar , bool includeLastBar )` |
| Method | SetLayoutAsSingle | — | `public void SetLayoutAsSingle ()` |
| Method | SetRebarShapeId | — | `public void SetRebarShapeId ( ElementId shapeId )` |
| Property | ArrayLength | — | `public double ArrayLength { get ; set ; }` |
| Property | BarsOnNormalSide | — | `public bool BarsOnNormalSide { get ; set ; }` |
| Property | BaseFinishingTurns | — | `public int BaseFinishingTurns { get ; set ; }` |
| Property | Height | — | `public double Height { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | MultiplanarDepth | — | `public double MultiplanarDepth { get ; set ; }` |
| Property | Normal | — | `public XYZ Normal { get ; }` |
| Property | Pitch | — | `public double Pitch { get ; set ; }` |
| Property | TopFinishingTurns | — | `public int TopFinishingTurns { get ; set ; }` |
| Property | UseRebarConstraintsToProduceVaryingBars | — | `public bool UseRebarConstraintsToProduceVaryingBars { get ; set ; }` |