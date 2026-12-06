---
type: AreaReinforcement
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 24
tags: [revit-api, class]
---

# AreaReinforcement

`Autodesk.Revit.DB.Structure.AreaReinforcement` · Revit 2026 · 24 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | ConvertRebarInSystemToRebars | — | `public static IList < ElementId > ConvertRebarInSystemToRebars ( Document doc , AreaReinforcement system )` |
| Method | Create | — | `` |
| Method | Create(Document, Element, IList<Curve>, XYZ, ElementId, ElementId, ElementId) | — | `public static AreaReinforcement Create ( Document document , Element hostElement , IList < Curve > curveArray , XYZ majorDirection , ElementId areaReinforcementTypeId , ElementId rebarBarTypeId , ElementId rebarHookTypeI` |
| Method | Create(Document, Element, XYZ, ElementId, ElementId, ElementId) | — | `public static AreaReinforcement Create ( Document document , Element hostElement , XYZ majorDirection , ElementId areaReinforcementTypeId , ElementId rebarBarTypeId , ElementId rebarHookTypeId )` |
| Method | GetBoundaryCurveIds | — | `public IList < ElementId > GetBoundaryCurveIds ()` |
| Method | GetHostId | — | `public ElementId GetHostId ()` |
| Method | GetLayerDirection | — | `public XYZ GetLayerDirection ( AreaReinforcementLayerType layer )` |
| Method | GetLineFromLayerAtIndex | — | `public Line GetLineFromLayerAtIndex ( AreaReinforcementLayerType layer , int linePositionIndex )` |
| Method | GetMovedLineTransform | — | `public Transform GetMovedLineTransform ( AreaReinforcementLayerType layer , int linePositionIndex )` |
| Method | GetNumberOfLines | — | `public int GetNumberOfLines ( AreaReinforcementLayerType layer )` |
| Method | GetRebarInSystemIds | — | `public IList < ElementId > GetRebarInSystemIds ()` |
| Method | IsLayerActive | — | `public bool IsLayerActive ( AreaReinforcementLayerType layer )` |
| Method | IsLineIncluded | — | `public bool IsLineIncluded ( AreaReinforcementLayerType layer , int linePositionIndex )` |
| Method | IsUnobscuredInView | — | `public bool IsUnobscuredInView ( View view )` |
| Method | MoveLine | — | `public void MoveLine ( XYZ translation , AreaReinforcementLayerType layer , int linePositionIndex )` |
| Method | RemoveAreaReinforcementSystem | — | `public static IList < ElementId > RemoveAreaReinforcementSystem ( Document doc , AreaReinforcement system )` |
| Method | ResetMovedLineTransform | — | `public void ResetMovedLineTransform ( AreaReinforcementLayerType layer , int linePositionIndex )` |
| Method | SetLayerActive | — | `public void SetLayerActive ( bool active , AreaReinforcementLayerType layer )` |
| Method | SetLineIncluded | — | `public void SetLineIncluded ( bool include , AreaReinforcementLayerType layer , int linePositionIndex )` |
| Method | SetUnobscuredInView | — | `public void SetUnobscuredInView ( View view , bool unobscured )` |
| Property | AdditionalBottomCoverOffset | — | `public double AdditionalBottomCoverOffset { get ; set ; }` |
| Property | AdditionalTopCoverOffset | — | `public double AdditionalTopCoverOffset { get ; set ; }` |
| Property | AreaReinforcementType | — | `public AreaReinforcementType AreaReinforcementType { get ; }` |
| Property | Direction | — | `public XYZ Direction { get ; }` |