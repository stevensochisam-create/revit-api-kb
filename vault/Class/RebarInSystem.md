---
type: RebarInSystem
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 38
tags: [revit-api, class]
---

# RebarInSystem

`Autodesk.Revit.DB.Structure.RebarInSystem` · Revit 2026 · 38 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanApplyPresentationMode | — | `public bool CanApplyPresentationMode ( View dBView )` |
| Method | CanEditIndividualBars | — | `public bool CanEditIndividualBars ()` |
| Method | ClearPresentationMode | — | `public void ClearPresentationMode ( View dBView )` |
| Method | DoesBarExistAtPosition | — | `public bool DoesBarExistAtPosition ( int barPosition )` |
| Method | FindMatchingPredefinedPresentationMode | — | `public RebarPresentationMode FindMatchingPredefinedPresentationMode ( View dBView )` |
| Method | GetBarIndexFromReference | — | `public int GetBarIndexFromReference ( Reference barReference )` |
| Method | GetBarPositionTransform | — | `public Transform GetBarPositionTransform ( int barPositionIndex )` |
| Method | GetBendData | — | `public RebarBendData GetBendData ()` |
| Method | GetCenterlineCurves | — | `public IList < Curve > GetCenterlineCurves ( bool adjustForSelfIntersection , bool suppressHooks , bool suppressBendRadius )` |
| Method | GetDistributionPath | — | `public Line GetDistributionPath ()` |
| Method | GetHookTypeId | — | `public ElementId GetHookTypeId ( int end )` |
| Method | GetHostId | — | `public ElementId GetHostId ()` |
| Method | GetMovedBarTransform | — | `public Transform GetMovedBarTransform ( int barPositionIndex )` |
| Method | GetPresentationMode | — | `public RebarPresentationMode GetPresentationMode ( View dBView )` |
| Method | GetReinforcementRoundingManager | — | `public RebarRoundingManager GetReinforcementRoundingManager ()` |
| Method | GetTransformedCenterlineCurves | — | `public IList < Curve > GetTransformedCenterlineCurves ( bool adjustForSelfIntersection , bool suppressHooks , bool suppressBendRadius , int barPositionIndex )` |
| Method | HasPresentationOverrides | — | `public bool HasPresentationOverrides ( View dBView )` |
| Method | IsBarHidden | — | `public bool IsBarHidden ( View view , int barIndex )` |
| Method | IsRebarInSection | — | `public bool IsRebarInSection ( View dBView )` |
| Method | IsUnobscuredInView | — | `public bool IsUnobscuredInView ( View view )` |
| Method | MoveBarInSet | — | `public void MoveBarInSet ( int barPositionIndex , Transform moveTransform )` |
| Method | ResetMovedBarTransform | — | `public void ResetMovedBarTransform ( int barPositionIndex )` |
| Method | SetBarHiddenStatus | — | `public void SetBarHiddenStatus ( View view , int barIndex , bool hide )` |
| Method | SetBarIncluded | — | `public void SetBarIncluded ( bool include , int barPositionIndex )` |
| Method | SetPresentationMode | — | `public void SetPresentationMode ( View dBView , RebarPresentationMode presentationMode )` |
| Method | SetUnobscuredInView | — | `public void SetUnobscuredInView ( View view , bool unobscured )` |
| Property | ArrayLength | — | `public double ArrayLength { get ; }` |
| Property | BarsOnNormalSide | — | `public bool BarsOnNormalSide { get ; }` |
| Property | LayoutRule | — | `public RebarLayoutRule LayoutRule { get ; }` |
| Property | MaxSpacing | — | `public double MaxSpacing { get ; }` |
| Property | Normal | — | `public XYZ Normal { get ; }` |
| Property | NumberOfBarPositions | — | `public int NumberOfBarPositions { get ; }` |
| Property | Quantity | — | `public int Quantity { get ; }` |
| Property | RebarShapeId | — | `public ElementId RebarShapeId { get ; }` |
| Property | ScheduleMark | — | `public string ScheduleMark { get ; set ; }` |
| Property | SystemId | — | `public ElementId SystemId { get ; }` |
| Property | TotalLength | — | `public double TotalLength { get ; }` |
| Property | Volume | — | `public double Volume { get ; }` |