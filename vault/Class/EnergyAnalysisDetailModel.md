---
type: EnergyAnalysisDetailModel
namespace: Autodesk.Revit.DB.Analysis
version: 2026
members: 13
tags: [revit-api, class]
---

# EnergyAnalysisDetailModel

`Autodesk.Revit.DB.Analysis.EnergyAnalysisDetailModel` · Revit 2026 · 13 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `public static EnergyAnalysisDetailModel Create ( Document document , EnergyAnalysisDetailModelOptions options )` |
| Method | GetAnalyticalOpenings | — | `public IList < EnergyAnalysisOpening > GetAnalyticalOpenings ()` |
| Method | GetAnalyticalShadingSurfaces | — | `public IList < EnergyAnalysisSurface > GetAnalyticalShadingSurfaces ()` |
| Method | GetAnalyticalSpaces | — | `public IList < EnergyAnalysisSpace > GetAnalyticalSpaces ()` |
| Method | GetAnalyticalSurfaces | — | `public IList < EnergyAnalysisSurface > GetAnalyticalSurfaces ()` |
| Method | GetMainEnergyAnalysisDetailModel | — | `public static EnergyAnalysisDetailModel GetMainEnergyAnalysisDetailModel ( Document document )` |
| Method | TransformModel | — | `public void TransformModel ()` |
| Property | BuildingTypeId | — | `public ElementId BuildingTypeId { get ; set ; }` |
| Property | ExportCategory | — | `public ElementId ExportCategory { get ; set ; }` |
| Property | ExportMullions | — | `public bool ExportMullions { get ; }` |
| Property | IncludeShadingSurfaces | — | `public bool IncludeShadingSurfaces { get ; }` |
| Property | SimplifyCurtainSystems | — | `public bool SimplifyCurtainSystems { get ; }` |
| Property | Tier | — | `public EnergyAnalysisDetailModelTier Tier { get ; }` |