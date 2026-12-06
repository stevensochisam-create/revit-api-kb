---
type: AnalysisDisplayStyle
namespace: Autodesk.Revit.DB.Analysis
version: 2026
members: 30
tags: [revit-api, class]
---

# AnalysisDisplayStyle

`Autodesk.Revit.DB.Analysis.AnalysisDisplayStyle` · Revit 2026 · 30 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CreateAnalysisDisplayStyle | — | `` |
| Method | CreateAnalysisDisplayStyle(Document, String, AnalysisDisplayColoredSurfaceSettings, AnalysisDisplayColorSettings, AnalysisDisplayLegendSettings) | — | `public static AnalysisDisplayStyle CreateAnalysisDisplayStyle ( Document document , string name , AnalysisDisplayColoredSurfaceSettings coloredSurfaceSettings , AnalysisDisplayColorSettings colorSettings , AnalysisDispla` |
| Method | CreateAnalysisDisplayStyle(Document, String, AnalysisDisplayDeformedShapeSettings, AnalysisDisplayColorSettings, AnalysisDisplayLegendSettings) | — | `public static AnalysisDisplayStyle CreateAnalysisDisplayStyle ( Document document , string name , AnalysisDisplayDeformedShapeSettings deformedShapeSettings , AnalysisDisplayColorSettings colorSettings , AnalysisDisplayL` |
| Method | CreateAnalysisDisplayStyle(Document, String, AnalysisDisplayDiagramSettings, AnalysisDisplayColorSettings, AnalysisDisplayLegendSettings) | — | `public static AnalysisDisplayStyle CreateAnalysisDisplayStyle ( Document document , string name , AnalysisDisplayDiagramSettings diagramSettings , AnalysisDisplayColorSettings colorSettings , AnalysisDisplayLegendSetting` |
| Method | CreateAnalysisDisplayStyle(Document, String, AnalysisDisplayMarkersAndTextSettings, AnalysisDisplayColorSettings, AnalysisDisplayLegendSettings) | — | `public static AnalysisDisplayStyle CreateAnalysisDisplayStyle ( Document document , string name , AnalysisDisplayMarkersAndTextSettings markersAndTextSettings , AnalysisDisplayColorSettings colorSettings , AnalysisDispla` |
| Method | CreateAnalysisDisplayStyle(Document, String, AnalysisDisplayVectorSettings, AnalysisDisplayColorSettings, AnalysisDisplayLegendSettings) | — | `public static AnalysisDisplayStyle CreateAnalysisDisplayStyle ( Document document , string name , AnalysisDisplayVectorSettings vectorSettings , AnalysisDisplayColorSettings colorSettings , AnalysisDisplayLegendSettings ` |
| Method | FindByName | — | `public static ElementId FindByName ( Document document , string name )` |
| Method | GetColorSettings | — | `public AnalysisDisplayColorSettings GetColorSettings ()` |
| Method | GetColoredSurfaceSettings | — | `public AnalysisDisplayColoredSurfaceSettings GetColoredSurfaceSettings ()` |
| Method | GetDeformedShapeSettings | — | `public AnalysisDisplayDeformedShapeSettings GetDeformedShapeSettings ()` |
| Method | GetDiagramSettings | — | `public AnalysisDisplayDiagramSettings GetDiagramSettings ()` |
| Method | GetElements | — | `public static ICollection < ElementId > GetElements ( Document document )` |
| Method | GetLegendSettings | — | `public AnalysisDisplayLegendSettings GetLegendSettings ()` |
| Method | GetMarkersAndTextSettings | — | `public AnalysisDisplayMarkersAndTextSettings GetMarkersAndTextSettings ()` |
| Method | GetVectorSettings | — | `public AnalysisDisplayVectorSettings GetVectorSettings ()` |
| Method | HasColoredSurfaceSettings | — | `public bool HasColoredSurfaceSettings ()` |
| Method | HasDeformedShapeSettings | — | `public bool HasDeformedShapeSettings ()` |
| Method | HasDiagramSettings | — | `public bool HasDiagramSettings ()` |
| Method | HasMarkersAndTextSettings | — | `public bool HasMarkersAndTextSettings ()` |
| Method | HasVectorSettings | — | `public bool HasVectorSettings ()` |
| Method | IsNameUnique | — | `public static bool IsNameUnique ( Document document , string name , AnalysisDisplayStyle excludedElement )` |
| Method | IsTextTypeIdValid | — | `public static bool IsTextTypeIdValid ( ElementId textTypeId , Document doc )` |
| Method | SetColorSettings | — | `public void SetColorSettings ( AnalysisDisplayColorSettings colorSettings )` |
| Method | SetColoredSurfaceSettings | — | `public void SetColoredSurfaceSettings ( AnalysisDisplayColoredSurfaceSettings coloredSurfaceSettings )` |
| Method | SetDeformedShapeSettings | — | `public void SetDeformedShapeSettings ( AnalysisDisplayDeformedShapeSettings deformedShapeSettings )` |
| Method | SetDiagramSettings | — | `public void SetDiagramSettings ( AnalysisDisplayDiagramSettings diagramSettings )` |
| Method | SetLegendSettings | — | `public void SetLegendSettings ( AnalysisDisplayLegendSettings legendSettings )` |
| Method | SetMarkersAndTextSettings | — | `public void SetMarkersAndTextSettings ( AnalysisDisplayMarkersAndTextSettings markersAndTextSettings )` |
| Method | SetName | — | `public void SetName ( string name )` |
| Method | SetVectorSettings | — | `public void SetVectorSettings ( AnalysisDisplayVectorSettings vectorSettings )` |