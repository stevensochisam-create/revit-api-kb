---
type: EnergyDataSettings
namespace: Autodesk.Revit.DB.Analysis
version: 2026
members: 66
tags: [revit-api, class]
---

# EnergyDataSettings

`Autodesk.Revit.DB.Analysis.EnergyDataSettings` · Revit 2026 · 66 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CheckAnalysisType | — | `public static bool CheckAnalysisType ( AnalysisMode analysisType )` |
| Method | CheckBuildingConstructionClass | — | `public static bool CheckBuildingConstructionClass ( HVACLoadConstructionClass buildingConstructionClass )` |
| Method | CheckBuildingEnvelope | — | `public static bool CheckBuildingEnvelope ( gbXMLExportBuildingEnvelope determinationMethod )` |
| Method | CheckBuildingHVACSystem | — | `public static bool CheckBuildingHVACSystem ( gbXMLBuildingHVACSystem buildingHVACSystem )` |
| Method | CheckBuildingOperatingSchedule | — | `public static bool CheckBuildingOperatingSchedule ( gbXMLBuildingOperatingSchedule buildingOperatingSchedule )` |
| Method | CheckBuildingType | — | `public static bool CheckBuildingType ( gbXMLBuildingType buildingType )` |
| Method | CheckConstructionSetElement | — | `public bool CheckConstructionSetElement ( ElementId constructionSetElementId )` |
| Method | CheckExportCategory | — | `public static bool CheckExportCategory ( ElementId exportCategoryId )` |
| Method | CheckExportComplexity | — | `public static bool CheckExportComplexity ( gbXMLExportComplexity exportComplexity )` |
| Method | CheckGroundPlane | — | `` |
| Method | CheckGroundPlane(Document, ElementId) | — | `public static bool CheckGroundPlane ( Document ccda , ElementId groundPlaneId )` |
| Method | CheckGroundPlane(ElementId) | — | `public bool CheckGroundPlane ( ElementId groundPlaneId )` |
| Method | CheckProjectPhase | — | `public bool CheckProjectPhase ( ElementId projectPhaseId )` |
| Method | CheckProjectReportType | — | `public static bool CheckProjectReportType ( HVACLoadLoadsReportType projectReportType )` |
| Method | CheckRangeOfPercentageGlazing | — | `public static bool CheckRangeOfPercentageGlazing ( double percentageGlazing )` |
| Method | CheckRangeOfPercentageSkylights | — | `public static bool CheckRangeOfPercentageSkylights ( double percentageSkylights )` |
| Method | CheckRangeOfShadeDepth | — | `public static bool CheckRangeOfShadeDepth ( double shadeDepth )` |
| Method | CheckRangeOfSillHeight | — | `public static bool CheckRangeOfSillHeight ( double sillHeight )` |
| Method | CheckRangeOfSkylightWidth | — | `public static bool CheckRangeOfSkylightWidth ( double skylightWidth )` |
| Method | CheckRangeOfSliverSpaceTolerance | — | `public static bool CheckRangeOfSliverSpaceTolerance ( double silverSpaceTolerance )` |
| Method | CheckServiceType | — | `public static bool CheckServiceType ( gbXMLServiceType serviceType )` |
| Method | GetBuildingConstructionSetElementId | — | `public static ElementId GetBuildingConstructionSetElementId ( Document ccda )` |
| Method | GetEnergyDataSettings | — | `public static EnergyDataSettings GetEnergyDataSettings ( Document doc )` |
| Method | GetFromDocument | — | `public static EnergyDataSettings GetFromDocument ( Document cda )` |
| Method | GetReportsFolderParsed | — | `public string GetReportsFolderParsed ()` |
| Method | IsDocumentUsingEnergyDataAnalyticalModel | — | `public static bool IsDocumentUsingEnergyDataAnalyticalModel ( Document ccda )` |
| Method | SetReportsFolder | — | `public void SetReportsFolder ( string folderPath )` |
| Property | AnalysisType | — | `public AnalysisMode AnalysisType { get ; set ; }` |
| Property | AnalyticalGridCellSize | — | `public double AnalyticalGridCellSize { get ; set ; }` |
| Property | BuildingConstructionClass | — | `public HVACLoadConstructionClass BuildingConstructionClass { get ; set ; }` |
| Property | BuildingEnvelopeDeterminationMethod | — | `public gbXMLExportBuildingEnvelope BuildingEnvelopeDeterminationMethod { get ; set ; }` |
| Property | BuildingHVACSystem | — | `public gbXMLBuildingHVACSystem BuildingHVACSystem { get ; set ; }` |
| Property | BuildingOperatingSchedule | — | `public gbXMLBuildingOperatingSchedule BuildingOperatingSchedule { get ; set ; }` |
| Property | BuildingType | — | `public gbXMLBuildingType BuildingType { get ; set ; }` |
| Property | BuildingTypeId | — | `public ElementId BuildingTypeId { get ; set ; }` |
| Property | CoreOffset | — | `public double CoreOffset { get ; set ; }` |
| Property | CreateAnalyticalModel | — | `public bool CreateAnalyticalModel { get ; }` |
| Property | DividePerimeter | — | `public bool DividePerimeter { get ; set ; }` |
| Property | EnergyModel | — | `public bool EnergyModel { get ; set ; }` |
| Property | ExportCategory | — | `public ElementId ExportCategory { get ; set ; }` |
| Property | ExportComplexity | — | `public gbXMLExportComplexity ExportComplexity { get ; set ; }` |
| Property | ExportDefaults | — | `public bool ExportDefaults { get ; set ; }` |
| Property | GroundPlane | — | `public ElementId GroundPlane { get ; set ; }` |
| Property | IncludeThermalProperties | — | `public bool IncludeThermalProperties { get ; set ; }` |
| Property | IsExportMullionsEnabled | — | `public bool IsExportMullionsEnabled { get ; }` |
| Property | IsExportShadingSurfacesEnabled | — | `public bool IsExportShadingSurfacesEnabled { get ; }` |
| Property | IsExportSimplifiedCurtainSystemsEnabled | — | `public bool IsExportSimplifiedCurtainSystemsEnabled { get ; }` |
| Property | IsGlazingShaded | — | `public bool IsGlazingShaded { get ; set ; }` |
| Property | OutsideAirChangesRatePerHour | — | `public double OutsideAirChangesRatePerHour { get ; set ; }` |
| Property | OutsideAirPerArea | — | `public double OutsideAirPerArea { get ; set ; }` |
| Property | OutsideAirPerPerson | — | `public double OutsideAirPerPerson { get ; set ; }` |
| Property | PercentageGlazing | — | `public double PercentageGlazing { get ; set ; }` |
| Property | PercentageSkylights | — | `public double PercentageSkylights { get ; set ; }` |
| Property | ProjectPhase | — | `public ElementId ProjectPhase { get ; set ; }` |
| Property | ProjectReportType | — | `public HVACLoadLoadsReportType ProjectReportType { get ; set ; }` |
| Property | ReportsFolder | — | `public string ReportsFolder { get ; }` |
| Property | ServiceType | — | `public gbXMLServiceType ServiceType { get ; set ; }` |
| Property | ShadeDepth | — | `public double ShadeDepth { get ; set ; }` |
| Property | SillHeight | — | `public double SillHeight { get ; set ; }` |
| Property | SkylightWidth | — | `public double SkylightWidth { get ; set ; }` |
| Property | SliverSpaceTolerance | — | `public double SliverSpaceTolerance { get ; set ; }` |
| Property | UseAirChangesPerHour | — | `public bool UseAirChangesPerHour { get ; set ; }` |
| Property | UseCurrentViewOnly | — | `public bool UseCurrentViewOnly { get ; set ; }` |
| Property | UseHeatingCredits | — | `public bool UseHeatingCredits { get ; set ; }` |
| Property | UseOutsideAirPerArea | — | `public bool UseOutsideAirPerArea { get ; set ; }` |
| Property | UseOutsideAirPerPerson | — | `public bool UseOutsideAirPerPerson { get ; set ; }` |