---
type: RebarFreeFormAccessor
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 43
tags: [revit-api, class]
---

# RebarFreeFormAccessor

`Autodesk.Revit.DB.Structure.RebarFreeFormAccessor` · Revit 2026 · 43 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddUpdatingSharedParameter | — | `public void AddUpdatingSharedParameter ( ElementId parameterId )` |
| Method | CanBeHookNormal | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarFreeFormAccessor.CanBeTerminationPlaneNormal instead.")] public bool CanBeHookNormal ( int bar` |
| Method | CanBeTerminationPlaneNormal | — | `public bool CanBeTerminationPlaneNormal ( int barIndex , int end , XYZ normal )` |
| Method | DisconnectFromServer | — | `public void DisconnectFromServer ()` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetCouplerIdAtIndex | — | `public ElementId GetCouplerIdAtIndex ( int barPositionIndex , int end )` |
| Method | GetCrankTypeIdAtIndex | — | `public ElementId GetCrankTypeIdAtIndex ( int barPositionIndex , int end )` |
| Method | GetCustomDistributionPath | — | `public IList < Curve > GetCustomDistributionPath ()` |
| Method | GetEndTreatmentTypeIdAtIndex | — | `public ElementId GetEndTreatmentTypeIdAtIndex ( int barPositionIndex , int end )` |
| Method | GetHookOrientationAngle | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use Rebar.GetTerminationRotationAngle instead.")] public double GetHookOrientationAngle ( int end )` |
| Method | GetHookOrientationAngleAtIndex | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarFreeFormAccessor.GetTerminationRotationAngleAtIndex instead.")] public double GetHookOrientati` |
| Method | GetHookOrientationAtIndex | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarFreeFormAccessor.GetTerminationOrientationAtIndex instead.")] public RebarHookOrientation GetH` |
| Method | GetHookPlaneNormalForBarIdx | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarFreeFormAccessor.GetTerminationPlaneNormalForBarIndex instead.")] public XYZ GetHookPlaneNorma` |
| Method | GetHookTypeIdAtIndex | — | `public ElementId GetHookTypeIdAtIndex ( int barPositionIndex , int end )` |
| Method | GetServerGUID | — | `public Guid GetServerGUID ()` |
| Method | GetShapeIdAtIndex | — | `public ElementId GetShapeIdAtIndex ( int barPositionIndex )` |
| Method | GetTerminationOrientationAtIndex | — | `public RebarTerminationOrientation GetTerminationOrientationAtIndex ( int barPositionIndex , int end )` |
| Method | GetTerminationPlaneNormalForBarIndex | — | `public XYZ GetTerminationPlaneNormalForBarIndex ( int end , int barPositionIndex )` |
| Method | GetTerminationRotationAngleAtIndex | — | `public double GetTerminationRotationAngleAtIndex ( int barPositionIndex , int end )` |
| Method | GetUpdatingSharedParameters | — | `public IList < ElementId > GetUpdatingSharedParameters ()` |
| Method | HasValidAlignedServer | — | `public bool HasValidAlignedServer ()` |
| Method | HasValidServer | — | `public bool HasValidServer ()` |
| Method | IsBarMatchedWithShapeInReverseOrder | — | `public bool IsBarMatchedWithShapeInReverseOrder ( int barPositionIndex )` |
| Method | IsUnconstrained | — | `public bool IsUnconstrained ()` |
| Method | RemoveUpdatingSharedParameter | — | `public void RemoveUpdatingSharedParameter ( ElementId parameterId )` |
| Method | SetCurves | — | `` |
| Method | SetCurves(IList<CurveLoop>) | — | `public RebarFreeFormValidationResult SetCurves ( IList < CurveLoop > curves )` |
| Method | SetCurves(IList<IList<Curve>>) | — | `public RebarFreeFormValidationResult SetCurves ( IList < IList < Curve >> curves )` |
| Method | SetHookOrientationAngle | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use Rebar.SetTerminationRotationAngle instead.")] public void SetHookOrientationAngle ( int end , doubl` |
| Method | SetHookPlaneNormalForBarIdx | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarFreeFormAccessor.SetTerminationPlaneNormalForBarIndex instead.")] public void SetHookPlaneNorm` |
| Method | SetLayoutAsFixedNumber | — | `public void SetLayoutAsFixedNumber ( int numberOfBars )` |
| Method | SetLayoutAsMaximumSpacing | — | `public void SetLayoutAsMaximumSpacing ( double spacing )` |
| Method | SetLayoutAsMinimumClearSpacing | — | `public void SetLayoutAsMinimumClearSpacing ( double spacing )` |
| Method | SetLayoutAsNumberWithSpacing | — | `public void SetLayoutAsNumberWithSpacing ( int numberOfBars , double spacing )` |
| Method | SetLayoutAsSingle | — | `public void SetLayoutAsSingle ()` |
| Method | SetReportedShape | — | `public void SetReportedShape ( ElementId rebarShapeId )` |
| Method | SetTerminationPlaneNormalForBarIndex | — | `public void SetTerminationPlaneNormalForBarIndex ( int end , int barPositionIndex , XYZ terminationPlaneNormal )` |
| Property | AlignedFreeFormSetOrientationOptions | — | `public AlignedFreeFormSetOrientationOptions AlignedFreeFormSetOrientationOptions { get ; set ; }` |
| Property | CycleCounter | — | `public int CycleCounter { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | RebarStyle | — | `public RebarStyle RebarStyle { get ; set ; }` |
| Property | StirrupTieAttachmentType | — | `public StirrupTieAttachmentType StirrupTieAttachmentType { get ; set ; }` |
| Property | WorkshopInstructions | — | `public RebarWorkInstructions WorkshopInstructions { get ; set ; }` |