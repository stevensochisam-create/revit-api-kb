---
type: RebarShapeDefinitionByArc
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 13
tags: [revit-api, class]
---

# RebarShapeDefinitionByArc

`Autodesk.Revit.DB.Structure.RebarShapeDefinitionByArc` · Revit 2026 · 13 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | RebarShapeDefinitionByArc | — | `` |
| Constructor | RebarShapeDefinitionByArc(Document, Double, Double, Int32, Int32) | — | `public RebarShapeDefinitionByArc ( Document doc , double height , double pitch , int baseFinishingTurns , int topFinishingTurns )` |
| Constructor | RebarShapeDefinitionByArc(Document, RebarShapeDefinitionByArcType) | — | `public RebarShapeDefinitionByArc ( Document doc , RebarShapeDefinitionByArcType type )` |
| Method | AddConstraintArcLength | — | `public void AddConstraintArcLength ( ElementId paramId )` |
| Method | AddConstraintChordLength | — | `public void AddConstraintChordLength ( ElementId paramId )` |
| Method | AddConstraintCircumference | — | `public void AddConstraintCircumference ( ElementId paramId , RebarShapeArcReferenceType arcRefType )` |
| Method | AddConstraintDiameter | — | `public void AddConstraintDiameter ( ElementId paramId , RebarShapeArcReferenceType arcRefType )` |
| Method | AddConstraintRadius | — | `public void AddConstraintRadius ( ElementId paramId , RebarShapeArcReferenceType arcRefType )` |
| Method | AddConstraintSagittaLength | — | `public void AddConstraintSagittaLength ( ElementId paramId )` |
| Method | GetConstraints | — | `public IList < RebarShapeConstraint > GetConstraints ()` |
| Method | SetArcTypeSpiral | — | `public void SetArcTypeSpiral ( double height , double pitch , int baseFinishingTurns , int topFinishingTurns )` |
| Method | SetConstraints | — | `public void SetConstraints ( IList < RebarShapeConstraint > constraints )` |
| Property | Type | — | `public RebarShapeDefinitionByArcType Type { get ; set ; }` |