---
type: SpatialFieldManager
namespace: Autodesk.Revit.DB.Analysis
version: 2026
members: 31
tags: [revit-api, class]
---

# SpatialFieldManager

`Autodesk.Revit.DB.Analysis.SpatialFieldManager` · Revit 2026 · 31 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddSpatialFieldPrimitive | — | `` |
| Method | AddSpatialFieldPrimitive | — | `public int AddSpatialFieldPrimitive ()` |
| Method | AddSpatialFieldPrimitive(Curve, Transform) | — | `public int AddSpatialFieldPrimitive ( Curve curve , Transform trf )` |
| Method | AddSpatialFieldPrimitive(Face, Transform) | — | `public int AddSpatialFieldPrimitive ( Face face , Transform trf )` |
| Method | AddSpatialFieldPrimitive(Reference) | — | `public int AddSpatialFieldPrimitive ( Reference reference )` |
| Method | AddSpatialFieldPrimitive(Reference, SpatialFieldPrimitiveHideMode) | — | `public int AddSpatialFieldPrimitive ( Reference reference , SpatialFieldPrimitiveHideMode hidingMode )` |
| Method | Clear | — | `public void Clear ()` |
| Method | CreateSpatialFieldManager | — | `public static SpatialFieldManager CreateSpatialFieldManager ( View view , int numberOfMeasurements )` |
| Method | GetLegend | — | `public AnalysisDisplayLegend GetLegend ()` |
| Method | GetMaximum | — | `public double GetMaximum ( int resultIndex , bool rawValue )` |
| Method | GetMinimum | — | `public double GetMinimum ( int resultIndex , bool rawValue )` |
| Method | GetRegisteredResults | — | `public IList < int > GetRegisteredResults ()` |
| Method | GetResultSchema | — | `public AnalysisResultSchema GetResultSchema ( int idx )` |
| Method | GetSpatialFieldManager | — | `public static SpatialFieldManager GetSpatialFieldManager ( View view )` |
| Method | IsResultSchemaNameUnique | — | `public bool IsResultSchemaNameUnique ( string name , int resultIndexToSkip )` |
| Method | IsTextTypeIdValid | — | `public static bool IsTextTypeIdValid ( ElementId textTypeId , Document doc )` |
| Method | RegisterResult | — | `public int RegisterResult ( AnalysisResultSchema resultSchema )` |
| Method | RemoveSpatialFieldPrimitive | — | `public void RemoveSpatialFieldPrimitive ( int idx )` |
| Method | SetMeasurementDescriptions | — | `public void SetMeasurementDescriptions ( IList < string > measurementDescriptions )` |
| Method | SetMeasurementNames | — | `public void SetMeasurementNames ( IList < string > measurementNames )` |
| Method | SetResultSchema | — | `public void SetResultSchema ( int idx , AnalysisResultSchema resultSchema )` |
| Method | UpdateSpatialFieldPrimitive | — | `public void UpdateSpatialFieldPrimitive ( int idx , FieldDomainPoints fieldDomainPoints , FieldValues fieldValues , int resultIndex )` |
| Property | AllowInteractiveSettings | — | `public bool AllowInteractiveSettings { get ; set ; }` |
| Property | CurrentMeasurement | — | `public int CurrentMeasurement { get ; set ; }` |
| Property | LegendPosition | — | `public XYZ LegendPosition { get ; set ; }` |
| Property | LegendShowConfigurationName | — | `public bool LegendShowConfigurationName { get ; set ; }` |
| Property | LegendShowDescription | — | `public bool LegendShowDescription { get ; set ; }` |
| Property | LegendTextTypeId | — | `public ElementId LegendTextTypeId { get ; set ; }` |
| Property | NumberOfMeasurements | — | `public int NumberOfMeasurements { get ; }` |
| Property | ResultsVisibleInView | — | `public bool ResultsVisibleInView { get ; set ; }` |
| Property | UseRangeForAllMeasurements | — | `public bool UseRangeForAllMeasurements { get ; set ; }` |