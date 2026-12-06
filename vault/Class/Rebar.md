---
type: Rebar
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 104
tags: [revit-api, class]
---

# Rebar

`Autodesk.Revit.DB.Structure.Rebar` · Revit 2026 · 104 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanApplyPresentationMode | — | `public bool CanApplyPresentationMode ( View dBView )` |
| Method | CanBeMatchedWithMultipleShapes | — | `public bool CanBeMatchedWithMultipleShapes ()` |
| Method | CanSuppressFirstOrLastBar | — | `public bool CanSuppressFirstOrLastBar ( View dBView , int end )` |
| Method | CanUseHookType | — | `public bool CanUseHookType ( ElementId proposedHookId )` |
| Method | ClearPresentationMode | — | `public void ClearPresentationMode ( View dBView )` |
| Method | ConstraintsCanBeEdited | — | `public bool ConstraintsCanBeEdited ()` |
| Method | ContainsValidArcRadiiForStyleAndBarType | — | `public static bool ContainsValidArcRadiiForStyleAndBarType ( IList < Curve > curves , RebarStyle style , RebarBarType barType )` |
| Method | CreateFreeForm | — | `` |
| Method | CreateFreeForm(Document, Guid, RebarBarType, Element) | — | `public static Rebar CreateFreeForm ( Document doc , Guid serverGUID , RebarBarType barType , Element host )` |
| Method | CreateFreeForm(Document, RebarBarType, Element, IList<CurveLoop>, RebarFreeFormValidationResult) | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use Rebar.CreateFreeForm(Document doc, RebarBarType barType, Element host, IList(CurveLoop) curves, Reb` |
| Method | CreateFreeForm(Document, RebarBarType, Element, IList<CurveLoop>, RebarStyle) | — | `public static RebarFreeFormCreationResult CreateFreeForm ( Document doc , RebarBarType barType , Element host , IList < CurveLoop > curves , RebarStyle style )` |
| Method | CreateFreeForm(Document, RebarBarType, Element, IList<IList<Curve>>, RebarFreeFormValidationResult) | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use Rebar.CreateFreeForm(Document doc, RebarBarType barType, Element host, IList(IList(Curve)) curves, ` |
| Method | CreateFreeForm(Document, RebarBarType, Element, IList<IList<Curve>>, RebarStyle) | — | `public static RebarFreeFormCreationResult CreateFreeForm ( Document doc , RebarBarType barType , Element host , IList < IList < Curve >> curves , RebarStyle style )` |
| Method | CreateFromCurves | — | `` |
| Method | CreateFromCurves(Document, RebarStyle, RebarBarType, Element, XYZ, IList<Curve>, BarTerminationsData, Boolean, Boolean) | — | `public static Rebar CreateFromCurves ( Document doc , RebarStyle style , RebarBarType barType , Element host , XYZ norm , IList < Curve > curves , BarTerminationsData barTerminationsData , bool useExistingShapeIfPossible` |
| Method | CreateFromCurves(Document, RebarStyle, RebarBarType, RebarHookType, RebarHookType, Element, XYZ, IList<Curve>, RebarHookOrientation, RebarHookOrientation, Boolean, Boolean) | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use Rebar.CreateFromCurves(Document doc, RebarStyle style, RebarBarType barType, Element host, XYZ norm` |
| Method | CreateFromCurves(Document, RebarStyle, RebarBarType, RebarHookType, RebarHookType, Element, XYZ, IList<Curve>, RebarHookOrientation, RebarHookOrientation, Double, Double, ElementId, ElementId, Boolean, Boolean) | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use Rebar.CreateFromCurves(Document doc, RebarStyle style, RebarBarType barType, Element host, XYZ norm` |
| Method | CreateFromCurvesAndShape | — | `` |
| Method | CreateFromCurvesAndShape(Document, RebarShape, RebarBarType, Element, XYZ, IList<Curve>, BarTerminationsData) | — | `public static Rebar CreateFromCurvesAndShape ( Document doc , RebarShape rebarShape , RebarBarType barType , Element host , XYZ norm , IList < Curve > curves , BarTerminationsData barTerminationsData )` |
| Method | CreateFromCurvesAndShape(Document, RebarShape, RebarBarType, RebarHookType, RebarHookType, Element, XYZ, IList<Curve>, RebarHookOrientation, RebarHookOrientation) | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use Rebar.CreateFromCurvesAndShape(Document doc, RebarShape rebarShape, RebarBarType barType, Element h` |
| Method | CreateFromCurvesAndShape(Document, RebarShape, RebarBarType, RebarHookType, RebarHookType, Element, XYZ, IList<Curve>, RebarHookOrientation, RebarHookOrientation, Double, Double, ElementId, ElementId) | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use Rebar.CreateFromCurvesAndShape(Document doc, RebarShape rebarShape, RebarBarType barType, Element h` |
| Method | CreateFromRebarShape | — | `public static Rebar CreateFromRebarShape ( Document doc , RebarShape rebarShape , RebarBarType barType , Element host , XYZ origin , XYZ xVec , XYZ yVec )` |
| Method | DoesBarExistAtPosition | — | `public bool DoesBarExistAtPosition ( int barPosition )` |
| Method | EnableCrankLengthOverride | — | `public void EnableCrankLengthOverride ( bool enable )` |
| Method | EnableHookLengthOverride | — | `public void EnableHookLengthOverride ( bool enable )` |
| Method | FindMatchingPredefinedPresentationMode | — | `public RebarPresentationMode FindMatchingPredefinedPresentationMode ( View dBView )` |
| Method | GetAllRebarShapeIds | — | `public IList < ElementId > GetAllRebarShapeIds ()` |
| Method | GetBarIndexFromReference | — | `public int GetBarIndexFromReference ( Reference barReference )` |
| Method | GetBendData | — | `public RebarBendData GetBendData ()` |
| Method | GetCenterlineCurves | — | `public IList < Curve > GetCenterlineCurves ( bool adjustForSelfIntersection , bool suppressHooksAndCranks , bool suppressBendRadius , MultiplanarOption multiplanarOption , int barPositionIndex )` |
| Method | GetCouplerId | — | `public ElementId GetCouplerId ( int end )` |
| Method | GetCrankAngledLength | — | `public double GetCrankAngledLength ( int end )` |
| Method | GetCrankLength | — | `public double GetCrankLength ( int end )` |
| Method | GetCrankOffsetLength | — | `public double GetCrankOffsetLength ( int end )` |
| Method | GetCrankRatio | — | `public double GetCrankRatio ( int end )` |
| Method | GetCrankStraightLength | — | `public double GetCrankStraightLength ( int end )` |
| Method | GetCrankTypeId | — | `public ElementId GetCrankTypeId ( int end )` |
| Method | GetEndTreatmentTypeId | — | `public ElementId GetEndTreatmentTypeId ( int end )` |
| Method | GetFreeFormAccessor | — | `public RebarFreeFormAccessor GetFreeFormAccessor ()` |
| Method | GetFullGeometryForView | — | `public GeometryElement GetFullGeometryForView ( View view )` |
| Method | GetHookOrientation | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use Rebar.GetTerminationOrientation instead.")] public RebarHookOrientation GetHookOrientation ( int en` |
| Method | GetHookRotationAngle | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use Rebar.GetTerminationRotationAngle instead.")] public double GetHookRotationAngle ( int end )` |
| Method | GetHookTypeId | — | `public ElementId GetHookTypeId ( int end )` |
| Method | GetHostId | — | `public ElementId GetHostId ()` |
| Method | GetLapLength | — | `public double GetLapLength ( int barEnd )` |
| Method | GetMovedBarTransform | — | `public Transform GetMovedBarTransform ( int barPositionIndex )` |
| Method | GetOverridableCrankParameters | — | `public RebarCrankOverridableParameters GetOverridableCrankParameters ()` |
| Method | GetOverridableHookParameters | — | `public void GetOverridableHookParameters ( out ISet < ElementId > startHookLengthPrameters , out ISet < ElementId > startHookTangentLengthParameters , out ISet < ElementId > endHookLengthParameters , out ISet < ElementId` |
| Method | GetParameterValueAtIndex | — | `public ParameterValue GetParameterValueAtIndex ( ElementId paramId , int barPositionIndex )` |
| Method | GetPresentationMode | — | `public RebarPresentationMode GetPresentationMode ( View dBView )` |
| Method | GetRebarConstraintsManager | — | `public RebarConstraintsManager GetRebarConstraintsManager ()` |
| Method | GetRebarSplice | — | `public RebarSplice GetRebarSplice ( int barEnd )` |
| Method | GetReinforcementRoundingManager | — | `public RebarRoundingManager GetReinforcementRoundingManager ()` |
| Method | GetShapeDrivenAccessor | — | `public RebarShapeDrivenAccessor GetShapeDrivenAccessor ()` |
| Method | GetShapeId | — | `public ElementId GetShapeId ()` |
| Method | GetSpliceStaggerLength | — | `public double GetSpliceStaggerLength ( int barEnd )` |
| Method | GetTerminationOrientation | — | `public RebarTerminationOrientation GetTerminationOrientation ( int end )` |
| Method | GetTerminationRotationAngle | — | `public double GetTerminationRotationAngle ( int end )` |
| Method | GetTransformedCenterlineCurves | — | `public IList < Curve > GetTransformedCenterlineCurves ( bool adjustForSelfIntersection , bool suppressHooksAndCranks , bool suppressBendRadius , MultiplanarOption multiplanarOption , int barPositionIndex )` |
| Method | HasPresentationOverrides | — | `public bool HasPresentationOverrides ( View dBView )` |
| Method | HookAngleMatchesRebarShapeDefinition | — | `public bool HookAngleMatchesRebarShapeDefinition ( int end , ElementId proposedHookId )` |
| Method | IsBarHidden | — | `public bool IsBarHidden ( View view , int barIndex )` |
| Method | IsCrankLengthOverrideEnabled | — | `public bool IsCrankLengthOverrideEnabled ()` |
| Method | IsHookLengthOverrideEnabled | — | `public bool IsHookLengthOverrideEnabled ()` |
| Method | IsRebarFreeForm | — | `public bool IsRebarFreeForm ()` |
| Method | IsRebarInSection | — | `public bool IsRebarInSection ( View dBView )` |
| Method | IsRebarShapeDriven | — | `public bool IsRebarShapeDriven ()` |
| Method | IsUnobscuredInView | — | `public bool IsUnobscuredInView ( View view )` |
| Method | MoveBarInSet | — | `public void MoveBarInSet ( int barPositionIndex , Transform moveTransform )` |
| Method | RebarShapeMatchesCurvesAndHooks | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarShape.RebarShapeMatchesCurvesAndTerminationsData(RebarShape rebarShape, RebarBarType barType, ` |
| Method | RebarShapeMatchesCurvesHooksAndEndTreatment | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarShape.RebarShapeMatchesCurvesAndTerminationsData(RebarShape rebarShape, RebarBarType barType, ` |
| Method | RemoveSplice | — | `public void RemoveSplice ( int barEnd )` |
| Method | ResetMovedBarTransform | — | `public void ResetMovedBarTransform ( int barPositionIndex )` |
| Method | SetBarHiddenStatus | — | `public void SetBarHiddenStatus ( View view , int barIndex , bool hide )` |
| Method | SetBarIncluded | — | `public void SetBarIncluded ( bool include , int barPositionIndex )` |
| Method | SetCrankAngledLengthOverride | — | `public void SetCrankAngledLengthOverride ( int end , double crankAngledLength )` |
| Method | SetCrankLengthOverride | — | `public void SetCrankLengthOverride ( int end , double crankLength )` |
| Method | SetCrankOffsetLengthOverride | — | `public void SetCrankOffsetLengthOverride ( int end , double crankOffsetLength )` |
| Method | SetCrankRatioOverride | — | `public void SetCrankRatioOverride ( int end , double crankRatio )` |
| Method | SetCrankStraightLengthOverride | — | `public void SetCrankStraightLengthOverride ( int end , double crankStraightLength )` |
| Method | SetCrankTypeId | — | `public void SetCrankTypeId ( int end , ElementId crankTypeId )` |
| Method | SetEndTreatmentTypeId | — | `public void SetEndTreatmentTypeId ( int end , ElementId endTreatmentTypeId )` |
| Method | SetHookOrientation | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use Rebar.SetTerminationOrientation instead.")] public void SetHookOrientation ( int end , RebarHookOri` |
| Method | SetHookRotationAngle | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use Rebar.SetTerminationRotationAngle instead.")] public void SetHookRotationAngle ( double rotationAng` |
| Method | SetHookTypeId | — | `public void SetHookTypeId ( int end , ElementId hookTypeId )` |
| Method | SetHostId | — | `public void SetHostId ( Document doc , ElementId hostId )` |
| Method | SetPresentationMode | — | `public void SetPresentationMode ( View dBView , RebarPresentationMode presentationMode )` |
| Method | SetTerminationOrientation | — | `public void SetTerminationOrientation ( int end , RebarTerminationOrientation terminationOrientation )` |
| Method | SetTerminationRotationAngle | — | `public void SetTerminationRotationAngle ( int end , double rotationAngle )` |
| Method | SetUnobscuredInView | — | `public void SetUnobscuredInView ( View view , bool unobscured )` |
| Property | CanHaveVaryingLengthBars | — | `public bool CanHaveVaryingLengthBars { get ; }` |
| Property | FreeFormAlignedServerGuid | — | `public static Guid FreeFormAlignedServerGuid { get ; }` |
| Property | FreeFormSurfaceServerGuid | — | `public static Guid FreeFormSurfaceServerGuid { get ; }` |
| Property | HasVariableLengthBars | — | `public bool HasVariableLengthBars { get ; }` |
| Property | IncludeFirstBar | — | `public bool IncludeFirstBar { get ; set ; }` |
| Property | IncludeLastBar | — | `public bool IncludeLastBar { get ; set ; }` |
| Property | LayoutRule | — | `public RebarLayoutRule LayoutRule { get ; }` |
| Property | MaxSpacing | — | `public double MaxSpacing { get ; set ; }` |
| Property | NumberOfBarPositions | — | `public int NumberOfBarPositions { get ; set ; }` |
| Property | Quantity | — | `public int Quantity { get ; }` |
| Property | ReadOnlyParameters | — | `public bool ReadOnlyParameters { get ; set ; }` |
| Property | ScheduleMark | — | `public string ScheduleMark { get ; set ; }` |
| Property | TotalLength | — | `public double TotalLength { get ; }` |
| Property | Volume | — | `public double Volume { get ; }` |