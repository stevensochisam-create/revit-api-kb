---
type: RebarUpdateCurvesData
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 46
tags: [revit-api, class]
---

# RebarUpdateCurvesData

`Autodesk.Revit.DB.Structure.RebarUpdateCurvesData` · Revit 2026 · 46 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetAttachmentType | — | `public StirrupTieAttachmentType GetAttachmentType ()` |
| Method | GetBarGeometry | — | `public IList < Curve > GetBarGeometry ( int barIndex )` |
| Method | GetBarModelDiameter | — | `public double GetBarModelDiameter ()` |
| Method | GetBarNominalDiameter | — | `public double GetBarNominalDiameter ()` |
| Method | GetBarsNumber | — | `public int GetBarsNumber ()` |
| Method | GetBendingRadius | — | `public double GetBendingRadius ()` |
| Method | GetChangedCustomHandles | — | `public IList < int > GetChangedCustomHandles ()` |
| Method | GetChangedSharedParameterGUIDs | — | `public IList < Guid > GetChangedSharedParameterGUIDs ()` |
| Method | GetCustomConstraints | — | `public IList < RebarConstraint > GetCustomConstraints ()` |
| Method | GetCycleCounter | — | `public int GetCycleCounter ()` |
| Method | GetDocument | — | `public Document GetDocument ()` |
| Method | GetEndConstraint | — | `public RebarConstraint GetEndConstraint ()` |
| Method | GetHookOrientationAngle | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarUpdateCurvesData.GetTerminationRotationAngle instead.")] public double GetHookOrientationAngle` |
| Method | GetHookPlaneNormalForBarIdx | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarUpdateCurvesData.GetTerminationPlaneNormalForBarIdx instead.")] public XYZ GetHookPlaneNormalF` |
| Method | GetHostId | — | `public ElementId GetHostId ()` |
| Method | GetLayoutRule | — | `public RebarLayoutRule GetLayoutRule ()` |
| Method | GetNumberOfBars | — | `public int GetNumberOfBars ()` |
| Method | GetRebarId | — | `public ElementId GetRebarId ()` |
| Method | GetRebarStyle | — | `public RebarStyle GetRebarStyle ()` |
| Method | GetStartConstraint | — | `public RebarConstraint GetStartConstraint ()` |
| Method | GetTerminationPlaneNormalForBarIdx | — | `public XYZ GetTerminationPlaneNormalForBarIdx ( int end , int barPositionIndex )` |
| Method | GetTerminationRotationAngle | — | `public double GetTerminationRotationAngle ( int end )` |
| Method | SetCycleCounter | — | `public void SetCycleCounter ( int cycleCounter )` |
| Method | SetHookOrientationAngle | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarUpdateCurvesData.SetTerminationRotationAngle instead.")] public void SetHookOrientationAngle (` |
| Method | SetHookPlaneNormalForBarIdx | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarUpdateCurvesData.SetTerminationPlaneNormalForBarIdx instead.")] public void SetHookPlaneNormal` |
| Method | SetTerminationPlaneNormalForBarIdx | — | `public void SetTerminationPlaneNormalForBarIdx ( int end , int barPositionIndex , XYZ terminationPlaneNormal )` |
| Method | SetTerminationRotationAngle | — | `public void SetTerminationRotationAngle ( int end , double angle )` |
| Property | AlignedFreeFormSetOrientationOptions | — | `public AlignedFreeFormSetOrientationOptions AlignedFreeFormSetOrientationOptions { get ; }` |
| Property | AreOrientationOptionsChanged | — | `public bool AreOrientationOptionsChanged { get ; }` |
| Property | AreWorkshopInstructionsChanged | — | `public bool AreWorkshopInstructionsChanged { get ; }` |
| Property | CycleCounterChanged | — | `public bool CycleCounterChanged { get ; }` |
| Property | ErrorMessage | — | `public string ErrorMessage { get ; set ; }` |
| Property | HostMirrored | — | `public bool HostMirrored { get ; set ; }` |
| Property | IsAttachmentTypeChanged | — | `public bool IsAttachmentTypeChanged { get ; }` |
| Property | IsBarsNumberChanged | — | `public bool IsBarsNumberChanged { get ; }` |
| Property | IsBendingRadiusChanged | — | `public bool IsBendingRadiusChanged { get ; }` |
| Property | IsEndConstraintChanged | — | `public bool IsEndConstraintChanged { get ; }` |
| Property | IsLayoutChanged | — | `public bool IsLayoutChanged { get ; }` |
| Property | IsReversed | — | `public bool IsReversed { get ; set ; }` |
| Property | IsSpacingChanged | — | `public bool IsSpacingChanged { get ; }` |
| Property | IsStartConstraintChanged | — | `public bool IsStartConstraintChanged { get ; }` |
| Property | IsStyleChanged | — | `public bool IsStyleChanged { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | Spacing | — | `public double Spacing { get ; }` |
| Property | WorkshopInstructions | — | `public RebarWorkInstructions WorkshopInstructions { get ; }` |