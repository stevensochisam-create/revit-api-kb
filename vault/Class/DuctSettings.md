---
type: DuctSettings
namespace: Autodesk.Revit.DB.Mechanical
version: 2026
members: 29
tags: [revit-api, class]
---

# DuctSettings

`Autodesk.Revit.DB.Mechanical.DuctSettings` · Revit 2026 · 29 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | GetDuctSettings | — | `public static DuctSettings GetDuctSettings ( Document document )` |
| Method | GetPressLossCalculationServerInfo | — | `public MEPCalculationServerInfo GetPressLossCalculationServerInfo ()` |
| Method | GetSpecificFittingAngleStatus | — | `public bool GetSpecificFittingAngleStatus ( double angle )` |
| Method | GetSpecificFittingAngles | — | `public IList < double > GetSpecificFittingAngles ()` |
| Method | IsNetworkBasedCalculationsEnabled | — | `public static bool IsNetworkBasedCalculationsEnabled ( Document document )` |
| Method | IsValidSpecificFittingAngle | — | `public bool IsValidSpecificFittingAngle ( double angle )` |
| Method | SetPressLossCalculationServerInfo | — | `public void SetPressLossCalculationServerInfo ( MEPCalculationServerInfo serverInfo )` |
| Method | SetSpecificFittingAngleStatus | — | `public void SetSpecificFittingAngleStatus ( double angle , bool useInLayout )` |
| Property | AirDensity | — | `public double AirDensity { get ; set ; }` |
| Property | AirDynamicViscosity | — | `public double AirDynamicViscosity { get ; set ; }` |
| Property | Centerline | — | `public string Centerline { get ; set ; }` |
| Property | ConnectorSeparator | — | `public string ConnectorSeparator { get ; set ; }` |
| Property | FittingAngleUsage | — | `public FittingAngleUsage FittingAngleUsage { get ; set ; }` |
| Property | FittingAnnotationSize | — | `public double FittingAnnotationSize { get ; set ; }` |
| Property | FlatOnBottom | — | `public string FlatOnBottom { get ; set ; }` |
| Property | FlatOnTop | — | `public string FlatOnTop { get ; set ; }` |
| Property | NetworkBasedCalculations | — | `public bool NetworkBasedCalculations { get ; set ; }` |
| Property | OvalDuctSizeSeparator | — | `public string OvalDuctSizeSeparator { get ; set ; }` |
| Property | OvalDuctSizeSuffix | — | `public string OvalDuctSizeSuffix { get ; set ; }` |
| Property | RectangularDuctSizeSeparator | — | `public string RectangularDuctSizeSeparator { get ; set ; }` |
| Property | RectangularDuctSizeSuffix | — | `public string RectangularDuctSizeSuffix { get ; set ; }` |
| Property | RiseDropAnnotationSize | — | `public double RiseDropAnnotationSize { get ; set ; }` |
| Property | RoundDuctSizePrefix | — | `public string RoundDuctSizePrefix { get ; set ; }` |
| Property | RoundDuctSizeSuffix | — | `public string RoundDuctSizeSuffix { get ; set ; }` |
| Property | SetDown | — | `public string SetDown { get ; set ; }` |
| Property | SetDownFromBottom | — | `public string SetDownFromBottom { get ; set ; }` |
| Property | SetUp | — | `public string SetUp { get ; set ; }` |
| Property | SetUpFromBottom | — | `public string SetUpFromBottom { get ; set ; }` |
| Property | UseAnnotationScaleForSingleLineFittings | — | `public bool UseAnnotationScaleForSingleLineFittings { get ; set ; }` |