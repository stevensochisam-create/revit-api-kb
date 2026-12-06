---
type: RebarContainerItem
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 58
tags: [revit-api, class]
---

# RebarContainerItem

`Autodesk.Revit.DB.Structure.RebarContainerItem` · Revit 2026 · 58 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanApplyPresentationMode | — | `public bool CanApplyPresentationMode ( View dBView )` |
| Method | CanUseHookType | — | `public bool CanUseHookType ( ElementId proposedHookId )` |
| Method | ClearPresentationMode | — | `public void ClearPresentationMode ( View dBView )` |
| Method | ComputeDrivingCurves | — | `public IList < Curve > ComputeDrivingCurves ()` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | DoesBarExistAtPosition | — | `public bool DoesBarExistAtPosition ( int barPosition )` |
| Method | FindMatchingPredefinedPresentationMode | — | `public RebarPresentationMode FindMatchingPredefinedPresentationMode ( View dBView )` |
| Method | GetBarPositionTransform | — | `public Transform GetBarPositionTransform ( int barPositionIndex )` |
| Method | GetBendData | — | `public RebarBendData GetBendData ()` |
| Method | GetCenterlineCurves | — | `` |
| Method | GetCenterlineCurves(Boolean, Boolean, Boolean) | — | `public IList < Curve > GetCenterlineCurves ( bool adjustForSelfIntersection , bool suppressHooks , bool suppressBendRadius )` |
| Method | GetCenterlineCurves(Boolean, Boolean, Boolean, MultiplanarOption) | — | `public IList < Curve > GetCenterlineCurves ( bool adjustForSelfIntersection , bool suppressHooks , bool suppressBendRadius , MultiplanarOption multiplanarOption )` |
| Method | GetDistributionPath | — | `public Line GetDistributionPath ()` |
| Method | GetHookOrientation | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarContainerItem.GetTerminationOrientation(int end) instead.")] public RebarHookOrientation GetHo` |
| Method | GetHookTypeId | — | `public ElementId GetHookTypeId ( int end )` |
| Method | GetPresentationMode | — | `public RebarPresentationMode GetPresentationMode ( View dBView )` |
| Method | GetTerminationOrientation | — | `public RebarTerminationOrientation GetTerminationOrientation ( int end )` |
| Method | HasPresentationOverrides | — | `public bool HasPresentationOverrides ( View dBView )` |
| Method | IsBarHidden | — | `public bool IsBarHidden ( View view , int barIndex )` |
| Method | IsRebarInSection | — | `public bool IsRebarInSection ( View dBView )` |
| Method | SetBarHiddenStatus | — | `public void SetBarHiddenStatus ( View view , int barIndex , bool hide )` |
| Method | SetFromCurves | — | `` |
| Method | SetFromCurves(RebarStyle, RebarBarType, RebarHookType, RebarHookType, XYZ, IList<Curve>, RebarHookOrientation, RebarHookOrientation, Boolean, Boolean) | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarContainerItem.SetFromCurves(RebarStyle style, RebarBarType barType, RebarHookType startHook, R` |
| Method | SetFromCurves(RebarStyle, RebarBarType, RebarHookType, RebarHookType, XYZ, IList<Curve>, RebarTerminationOrientation, RebarTerminationOrientation, Boolean, Boolean) | — | `public void SetFromCurves ( RebarStyle style , RebarBarType barType , RebarHookType startHook , RebarHookType endHook , XYZ norm , IList < Curve > curves , RebarTerminationOrientation startHookOrient , RebarTerminationOr` |
| Method | SetFromCurvesAndShape | — | `` |
| Method | SetFromCurvesAndShape(RebarShape, RebarBarType, RebarHookType, RebarHookType, XYZ, IList<Curve>, RebarHookOrientation, RebarHookOrientation) | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarContainerItem.SetFromCurvesAndShape(RebarShape rebarShape, RebarBarType barType, RebarHookType` |
| Method | SetFromCurvesAndShape(RebarShape, RebarBarType, RebarHookType, RebarHookType, XYZ, IList<Curve>, RebarTerminationOrientation, RebarTerminationOrientation) | — | `public void SetFromCurvesAndShape ( RebarShape rebarShape , RebarBarType barType , RebarHookType startHook , RebarHookType endHook , XYZ norm , IList < Curve > curves , RebarTerminationOrientation startHookOrient , Rebar` |
| Method | SetFromRebar | — | `public void SetFromRebar ( Rebar rebar )` |
| Method | SetFromRebarShape | — | `public void SetFromRebarShape ( RebarShape rebarShape , RebarBarType barType , XYZ origin , XYZ xVec , XYZ yVec )` |
| Method | SetHookOrientation | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarContainerItem.SetTerminationOrientation(int end, RebarTerminationOrientation hookOrientation) ` |
| Method | SetHookTypeId | — | `public void SetHookTypeId ( int end , ElementId hookTypeId )` |
| Method | SetLayoutAsFixedNumber | — | `public void SetLayoutAsFixedNumber ( int numberOfBarPositions , double arrayLength , bool barsOnNormalSide , bool includeFirstBar , bool includeLastBar )` |
| Method | SetLayoutAsMaximumSpacing | — | `public void SetLayoutAsMaximumSpacing ( double spacing , double arrayLength , bool barsOnNormalSide , bool includeFirstBar , bool includeLastBar )` |
| Method | SetLayoutAsMinimumClearSpacing | — | `public void SetLayoutAsMinimumClearSpacing ( double spacing , double arrayLength , bool barsOnNormalSide , bool includeFirstBar , bool includeLastBar )` |
| Method | SetLayoutAsNumberWithSpacing | — | `public void SetLayoutAsNumberWithSpacing ( int numberOfBarPositions , double spacing , bool barsOnNormalSide , bool includeFirstBar , bool includeLastBar )` |
| Method | SetLayoutAsSingle | — | `public void SetLayoutAsSingle ()` |
| Method | SetPresentationMode | — | `public void SetPresentationMode ( View dBView , RebarPresentationMode presentationMode )` |
| Method | SetTerminationOrientation | — | `public void SetTerminationOrientation ( int end , RebarTerminationOrientation hookOrientation )` |
| Property | ArrayLength | — | `public double ArrayLength { get ; set ; }` |
| Property | BarTypeId | — | `public ElementId BarTypeId { get ; }` |
| Property | BarsOnNormalSide | — | `public bool BarsOnNormalSide { get ; set ; }` |
| Property | BaseFinishingTurns | — | `public int BaseFinishingTurns { get ; set ; }` |
| Property | Height | — | `public double Height { get ; set ; }` |
| Property | IncludeFirstBar | — | `public bool IncludeFirstBar { get ; set ; }` |
| Property | IncludeLastBar | — | `public bool IncludeLastBar { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | ItemIndex | — | `public int ItemIndex { get ; }` |
| Property | LayoutRule | — | `public RebarLayoutRule LayoutRule { get ; }` |
| Property | MaxSpacing | — | `public double MaxSpacing { get ; set ; }` |
| Property | MultiplanarDepth | — | `public double MultiplanarDepth { get ; set ; }` |
| Property | Normal | — | `public XYZ Normal { get ; }` |
| Property | NumberOfBarPositions | — | `public int NumberOfBarPositions { get ; set ; }` |
| Property | Pitch | — | `public double Pitch { get ; set ; }` |
| Property | Quantity | — | `public int Quantity { get ; }` |
| Property | RebarShapeId | — | `public ElementId RebarShapeId { get ; set ; }` |
| Property | TopFinishingTurns | — | `public int TopFinishingTurns { get ; set ; }` |
| Property | TotalLength | — | `public double TotalLength { get ; }` |
| Property | Volume | — | `public double Volume { get ; }` |