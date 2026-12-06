---
type: PathReinforcement
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 21
tags: [revit-api, class]
---

# PathReinforcement

`Autodesk.Revit.DB.Structure.PathReinforcement` · Revit 2026 · 21 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | ConvertRebarInSystemToRebars | — | `public static IList < ElementId > ConvertRebarInSystemToRebars ( Document doc , PathReinforcement system )` |
| Method | Create | — | `` |
| Method | Create(Document, Element, IList<Curve>, Boolean, ElementId, ElementId, ElementId, ElementId) | — | `public static PathReinforcement Create ( Document document , Element hostElement , IList < Curve > curveArray , bool flip , ElementId pathReinforcementTypeId , ElementId rebarBarTypeId , ElementId startRebarHookTypeId , ` |
| Method | Create(Document, Element, IList<Curve>, Boolean, ElementId, ElementId, ElementId, ElementId, ElementId) | — | `public static PathReinforcement Create ( Document document , Element hostElement , IList < Curve > curveArray , bool flip , ElementId pathReinforcementTypeId , ElementId rebarBarTypeId , ElementId startRebarHookTypeId , ` |
| Method | GetCurveElementIds | — | `public IList < ElementId > GetCurveElementIds ()` |
| Method | GetHostId | — | `public ElementId GetHostId ()` |
| Method | GetOrCreateDefaultRebarShape | — | `public static ElementId GetOrCreateDefaultRebarShape ( Document document , ElementId rebarBarTypeId , ElementId startRebarHookTypeId , ElementId endRebarHookTypeId )` |
| Method | GetRebarInSystemIds | — | `public IList < ElementId > GetRebarInSystemIds ()` |
| Method | IsAlternatingLayerEnabled | — | `public bool IsAlternatingLayerEnabled ()` |
| Method | IsUnobscuredInView | — | `public bool IsUnobscuredInView ( View view )` |
| Method | IsValidAlternatingBarOrientation | — | `public bool IsValidAlternatingBarOrientation ( ReinforcementBarOrientation orientation )` |
| Method | IsValidPrimaryBarOrientation | — | `public bool IsValidPrimaryBarOrientation ( ReinforcementBarOrientation orientation )` |
| Method | IsValidRebarShapeId | — | `public static bool IsValidRebarShapeId ( Document aDoc , ElementId elementId )` |
| Method | RemovePathReinforcementSystem | — | `public static IList < ElementId > RemovePathReinforcementSystem ( Document doc , PathReinforcement system )` |
| Method | SetUnobscuredInView | — | `public void SetUnobscuredInView ( View view , bool unobscured )` |
| Property | AdditionalOffset | — | `public double AdditionalOffset { get ; set ; }` |
| Property | AlternatingBarOrientation | — | `public ReinforcementBarOrientation AlternatingBarOrientation { get ; set ; }` |
| Property | AlternatingBarShapeId | — | `public ElementId AlternatingBarShapeId { get ; set ; }` |
| Property | PathReinforcementType | — | `public PathReinforcementType PathReinforcementType { get ; }` |
| Property | PrimaryBarOrientation | — | `public ReinforcementBarOrientation PrimaryBarOrientation { get ; set ; }` |
| Property | PrimaryBarShapeId | — | `public ElementId PrimaryBarShapeId { get ; set ; }` |