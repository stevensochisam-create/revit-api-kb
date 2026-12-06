---
type: RebarShapeDefinition
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 14
tags: [revit-api, class]
---

# RebarShapeDefinition

`Autodesk.Revit.DB.Structure.RebarShapeDefinition` · Revit 2026 · 14 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddFormulaParameter | — | `public void AddFormulaParameter ( ElementId paramId , string formula )` |
| Method | AddParameter | — | `public void AddParameter ( ElementId paramId , double defaultValue )` |
| Method | CheckDefaultParameterValues | — | `public bool CheckDefaultParameterValues ( double bendRadius , double barDiameter )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetParameterDefaultValue | — | `public double GetParameterDefaultValue ( ElementId paramId )` |
| Method | GetParameterFormula | — | `public string GetParameterFormula ( ElementId paramId )` |
| Method | GetParameters | — | `public IList < ElementId > GetParameters ()` |
| Method | HasParameter | — | `public bool HasParameter ( ElementId paramId )` |
| Method | RemoveParameter | — | `public void RemoveParameter ( ElementId paramId )` |
| Method | SetParameterDefaultValue | — | `public void SetParameterDefaultValue ( ElementId paramId , double value )` |
| Method | SetParameterFormula | — | `public void SetParameterFormula ( ElementId paramId , string formula )` |
| Property | Complete | — | `public bool Complete { get ; }` |
| Property | IsPlanar | — | `public bool IsPlanar { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |