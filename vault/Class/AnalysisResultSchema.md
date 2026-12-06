---
type: AnalysisResultSchema
namespace: Autodesk.Revit.DB.Analysis
version: 2026
members: 16
tags: [revit-api, class]
---

# AnalysisResultSchema

`Autodesk.Revit.DB.Analysis.AnalysisResultSchema` · Revit 2026 · 16 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | AnalysisResultSchema | — | `` |
| Constructor | AnalysisResultSchema(AnalysisResultSchema) | — | `public AnalysisResultSchema ( AnalysisResultSchema other )` |
| Constructor | AnalysisResultSchema(String, String) | — | `public AnalysisResultSchema ( string name , string description )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetNumberOfUnits | — | `public int GetNumberOfUnits ()` |
| Method | GetUnitsMultiplier | — | `public double GetUnitsMultiplier ( int index )` |
| Method | GetUnitsName | — | `public string GetUnitsName ( int index )` |
| Method | IsEqual | — | `public bool IsEqual ( AnalysisResultSchema other )` |
| Method | SetUnits | — | `public void SetUnits ( IList < string > names , IList < double > multipliers )` |
| Property | AnalysisDisplayStyleId | — | `public ElementId AnalysisDisplayStyleId { get ; set ; }` |
| Property | CurrentUnits | — | `public int CurrentUnits { get ; set ; }` |
| Property | Description | — | `public string Description { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | IsVisible | — | `public bool IsVisible { get ; set ; }` |
| Property | Name | — | `public string Name { get ; set ; }` |
| Property | Scale | — | `public double Scale { get ; set ; }` |