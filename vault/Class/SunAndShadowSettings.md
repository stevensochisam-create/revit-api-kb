---
type: SunAndShadowSettings
namespace: Autodesk.Revit.DB
version: 2026
members: 36
tags: [revit-api, class]
---

# SunAndShadowSettings

`Autodesk.Revit.DB.SunAndShadowSettings` · Revit 2026 · 36 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CalculateTimeZone | — | `public static double CalculateTimeZone ( double latitude , double longitude )` |
| Method | FitToModel | — | `public void FitToModel ()` |
| Method | GetActiveSunAndShadowSettings | — | `public static Element GetActiveSunAndShadowSettings ( Document aDocument )` |
| Method | GetFrameAltitude | — | `public double GetFrameAltitude ( double frame )` |
| Method | GetFrameAzimuth | — | `public double GetFrameAzimuth ( double frame )` |
| Method | GetFrameTime | — | `public DateTime GetFrameTime ( double frame )` |
| Method | GetMatchingPreset | — | `public string GetMatchingPreset ()` |
| Method | GetSunrise | — | `public DateTime GetSunrise ( DateTime date )` |
| Method | GetSunset | — | `public DateTime GetSunset ( DateTime date )` |
| Method | IsAfterStartDateAndTime | — | `public bool IsAfterStartDateAndTime ( DateTime time )` |
| Method | IsBeforeEndDateAndTime | — | `public bool IsBeforeEndDateAndTime ( DateTime time )` |
| Method | IsFrameValid | — | `public bool IsFrameValid ( double frame )` |
| Method | IsGroundPlaneLevelValid | — | `public bool IsGroundPlaneLevelValid ( ElementId levelId )` |
| Method | IsTimeIntervalValid | — | `public bool IsTimeIntervalValid ( SunStudyTimeInterval interval )` |
| Property | ActiveFrame | — | `public double ActiveFrame { get ; set ; }` |
| Property | ActiveFrameTime | — | `public DateTime ActiveFrameTime { get ; }` |
| Property | Altitude | — | `public double Altitude { get ; set ; }` |
| Property | Azimuth | — | `public double Azimuth { get ; set ; }` |
| Property | EndDateAndTime | — | `public DateTime EndDateAndTime { get ; set ; }` |
| Property | GroundPlaneHeight | — | `public double GroundPlaneHeight { get ; }` |
| Property | GroundPlaneLevelId | — | `public ElementId GroundPlaneLevelId { get ; set ; }` |
| Property | Latitude | — | `public double Latitude { get ; }` |
| Property | Longitude | — | `public double Longitude { get ; }` |
| Property | NumberOfFrames | — | `public double NumberOfFrames { get ; }` |
| Property | ProjectLocationId | — | `public ElementId ProjectLocationId { get ; }` |
| Property | ProjectLocationName | — | `public string ProjectLocationName { get ; }` |
| Property | RelativeToView | — | `public bool RelativeToView { get ; set ; }` |
| Property | SharesSettings | — | `public bool SharesSettings { get ; set ; }` |
| Property | StartDateAndTime | — | `public DateTime StartDateAndTime { get ; set ; }` |
| Property | SunAndShadowType | — | `public SunAndShadowType SunAndShadowType { get ; set ; }` |
| Property | SunriseToSunset | — | `public bool SunriseToSunset { get ; set ; }` |
| Property | TimeInterval | — | `public SunStudyTimeInterval TimeInterval { get ; set ; }` |
| Property | TimeZone | — | `public double TimeZone { get ; }` |
| Property | UsesDST | — | `public bool UsesDST { get ; }` |
| Property | UsesGroundPlane | — | `public bool UsesGroundPlane { get ; set ; }` |
| Property | Visible | — | `public bool Visible { get ; set ; }` |