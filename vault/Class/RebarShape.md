---
type: RebarShape
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 26
tags: [revit-api, class]
---

# RebarShape

`Autodesk.Revit.DB.Structure.RebarShape` · Revit 2026 · 26 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(Document, RebarShapeDefinition, RebarShapeMultiplanarDefinition, RebarStyle, StirrupTieAttachmentType, Int32, RebarHookOrientation, Int32, RebarHookOrientation, Int32) | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarShape.Create(Document doc, RebarShapeDefinition definition, RebarShapeMultiplanarDefinition mu` |
| Method | Create(Document, RebarShapeDefinition, RebarShapeMultiplanarDefinition, RebarStyle, StirrupTieAttachmentType, Int32, RebarHookOrientation, Int32, RebarHookOrientation, Int32, Double, Double, ElementId, ElementId) | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarShape.Create(Document doc, RebarShapeDefinition definition, RebarShapeMultiplanarDefinition mu` |
| Method | Create(Document, RebarShapeDefinition, RebarShapeMultiplanarDefinition, RebarStyle, StirrupTieAttachmentType, Int32, RebarShapeTerminationsData) | — | `public static RebarShape Create ( Document doc , RebarShapeDefinition definition , RebarShapeMultiplanarDefinition multiplanarDefinition , RebarStyle style , StirrupTieAttachmentType attachmentType , int higherEnd , Reba` |
| Method | GetAllowed | — | `public bool GetAllowed ( RebarBarType barType )` |
| Method | GetCurvesForBrowser | — | `public IList < Curve > GetCurvesForBrowser ()` |
| Method | GetDefaultHookAngle | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarShape.GetTerminationsData().HookAngleAtStart or RebarShape.GetTerminationsData().HookAngleAtEn` |
| Method | GetDefaultHookOrientation | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarShape.GetTerminationsData().TerminationOrientationAtStart or RebarShape.GetTerminationsData().` |
| Method | GetEndTreatmentTypeId | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarShape.GetTerminationsData().EndTreatmentTypeIdAtStart or RebarShape.GetTerminationsData().EndT` |
| Method | GetHookRotationAngle | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarShape.GetTerminationsData().TerminationRotationAngleAtStart or RebarShape.GetTerminationsData(` |
| Method | GetMultiplanarDefinition | — | `public RebarShapeMultiplanarDefinition GetMultiplanarDefinition ()` |
| Method | GetRebarShapeDefinition | — | `public RebarShapeDefinition GetRebarShapeDefinition ()` |
| Method | GetTerminationsData | — | `public RebarShapeTerminationsData GetTerminationsData ()` |
| Method | HasEndTreatment | — | `public bool HasEndTreatment ()` |
| Method | IsSameShapeIgnoringHooks | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarShape.IsSameShapeIgnoringTerminations instead.")] public bool IsSameShapeIgnoringHooks ( Rebar` |
| Method | IsSameShapeIgnoringTerminations | — | `public bool IsSameShapeIgnoringTerminations ( RebarShape otherShape )` |
| Method | RebarShapeMatchesCurvesAndTerminationsData | — | `public static bool RebarShapeMatchesCurvesAndTerminationsData ( RebarShape rebarShape , RebarBarType barType , XYZ norm , IList < Curve > curves , RebarShapeTerminationsData rebarShapeTerminationsData )` |
| Method | SetAllowed | — | `public void SetAllowed ( RebarBarType barType , bool allowed )` |
| Method | SetEndTreatmentTypeId | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please create a new shape using RebarShape.Create(Document doc, RebarShapeDefinition definition, RebarShapeMul` |
| Method | SetHookRotationAngle | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please create a new shape using RebarShape.Create(Document doc, RebarShapeDefinition definition, RebarShapeMul` |
| Property | HigherEnd | — | `public int HigherEnd { get ; }` |
| Property | RebarStyle | — | `public RebarStyle RebarStyle { get ; }` |
| Property | ShapeFamilyId | — | `public ElementId ShapeFamilyId { get ; }` |
| Property | SimpleArc | — | `public bool SimpleArc { get ; }` |
| Property | SimpleLine | — | `public bool SimpleLine { get ; }` |
| Property | StirrupTieAttachment | — | `public StirrupTieAttachmentType StirrupTieAttachment { get ; }` |