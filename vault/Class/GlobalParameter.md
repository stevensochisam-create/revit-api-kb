---
type: GlobalParameter
namespace: Autodesk.Revit.DB
version: 2026
members: 19
tags: [revit-api, class]
---

# GlobalParameter

`Autodesk.Revit.DB.GlobalParameter` · Revit 2026 · 19 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanChangeReporting | — | `public bool CanChangeReporting ()` |
| Method | CanLabelDimension | — | `public bool CanLabelDimension ( ElementId dimensionId )` |
| Method | Create | — | `public static GlobalParameter Create ( Document document , string name , ForgeTypeId specTypeId )` |
| Method | GetAffectedElements | — | `public ISet < ElementId > GetAffectedElements ()` |
| Method | GetAffectedGlobalParameters | — | `public ISet < ElementId > GetAffectedGlobalParameters ()` |
| Method | GetFormula | — | `public string GetFormula ()` |
| Method | GetLabelName | — | `public string GetLabelName ()` |
| Method | GetLabeledDimensions | — | `public ISet < ElementId > GetLabeledDimensions ()` |
| Method | GetValue | — | `public ParameterValue GetValue ()` |
| Method | HasValidTypeForReporting | — | `public bool HasValidTypeForReporting ()` |
| Method | IsValidFormula | — | `public bool IsValidFormula ( string expression )` |
| Method | LabelDimension | — | `public void LabelDimension ( ElementId dimensionId )` |
| Method | SetDrivingDimension | — | `public void SetDrivingDimension ( ElementId dimensionId )` |
| Method | SetFormula | — | `public void SetFormula ( string expression )` |
| Method | SetValue | — | `public void SetValue ( ParameterValue value )` |
| Method | UnlabelDimension | — | `public void UnlabelDimension ( ElementId dimensionId )` |
| Property | IsDrivenByDimension | — | `public bool IsDrivenByDimension { get ; }` |
| Property | IsDrivenByFormula | — | `public bool IsDrivenByFormula { get ; }` |
| Property | IsReporting | — | `public bool IsReporting { get ; set ; }` |