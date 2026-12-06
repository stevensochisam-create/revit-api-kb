---
type: PipeSettings
namespace: Autodesk.Revit.DB.Plumbing
version: 2026
members: 26
tags: [revit-api, class]
---

# PipeSettings

`Autodesk.Revit.DB.Plumbing.PipeSettings` · Revit 2026 · 26 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddPipeSlope | — | `public void AddPipeSlope ( double slope )` |
| Method | GetFlowConvertionServerInfo | — | `public MEPCalculationServerInfo GetFlowConvertionServerInfo ()` |
| Method | GetPipeSettings | — | `public static PipeSettings GetPipeSettings ( Document document )` |
| Method | GetPipeSlopes | — | `public IList < double > GetPipeSlopes ()` |
| Method | GetSpecificFittingAngleStatus | — | `public bool GetSpecificFittingAngleStatus ( double angle )` |
| Method | GetSpecificFittingAngles | — | `public IList < double > GetSpecificFittingAngles ()` |
| Method | IsAnalysisForClosedLoopHydronicPipingNetworksEnabled | — | `public static bool IsAnalysisForClosedLoopHydronicPipingNetworksEnabled ( Document ccda )` |
| Method | IsValidSpecificFittingAngle | — | `public bool IsValidSpecificFittingAngle ( double angle )` |
| Method | SetFlowConvertionServerInfo | — | `public void SetFlowConvertionServerInfo ( MEPCalculationServerInfo serverInfo )` |
| Method | SetPipeSlopes | — | `public void SetPipeSlopes ( IList < double > slopes )` |
| Method | SetSpecificFittingAngleStatus | — | `public void SetSpecificFittingAngleStatus ( double angle , bool bStatus )` |
| Property | AnalysisForClosedLoopHydronicPipingNetworks | — | `public bool AnalysisForClosedLoopHydronicPipingNetworks { get ; set ; }` |
| Property | Centerline | — | `public string Centerline { get ; set ; }` |
| Property | ConnectorSeparator | — | `public string ConnectorSeparator { get ; set ; }` |
| Property | ConnectorTolerance | — | `public double ConnectorTolerance { get ; set ; }` |
| Property | FittingAngleUsage | — | `public FittingAngleUsage FittingAngleUsage { get ; set ; }` |
| Property | FittingAnnotationSize | — | `public double FittingAnnotationSize { get ; set ; }` |
| Property | FlatOnBottom | — | `public string FlatOnBottom { get ; set ; }` |
| Property | FlatOnTop | — | `public string FlatOnTop { get ; set ; }` |
| Property | SetDown | — | `public string SetDown { get ; set ; }` |
| Property | SetDownFromBottom | — | `public string SetDownFromBottom { get ; set ; }` |
| Property | SetUp | — | `public string SetUp { get ; set ; }` |
| Property | SetUpFromBottom | — | `public string SetUpFromBottom { get ; set ; }` |
| Property | SizePrefix | — | `public string SizePrefix { get ; set ; }` |
| Property | SizeSuffix | — | `public string SizeSuffix { get ; set ; }` |
| Property | UseAnnotationScaleForSingleLineFittings | — | `public bool UseAnnotationScaleForSingleLineFittings { get ; set ; }` |