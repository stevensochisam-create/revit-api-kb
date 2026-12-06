---
type: SiteLocation
namespace: Autodesk.Revit.DB
version: 2026
members: 12
tags: [revit-api, class]
---

# SiteLocation

`Autodesk.Revit.DB.SiteLocation` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | ConvertFromProjectTime | — | `public DateTime ConvertFromProjectTime ( DateTime projectTime )` |
| Method | ConvertToProjectTime | — | `public DateTime ConvertToProjectTime ( DateTime inputTime )` |
| Method | IsCompatibleWith | — | `public bool IsCompatibleWith ( SiteLocation otherSiteLocation )` |
| Method | SetGeoCoordinateSystem | — | `public void SetGeoCoordinateSystem ( string coordSystem )` |
| Property | Elevation | — | `public double Elevation { get ; }` |
| Property | GeoCoordinateSystemDefinition | — | `public string GeoCoordinateSystemDefinition { get ; }` |
| Property | GeoCoordinateSystemId | — | `public string GeoCoordinateSystemId { get ; }` |
| Property | Latitude | — | `public double Latitude { get ; set ; }` |
| Property | Longitude | — | `public double Longitude { get ; set ; }` |
| Property | PlaceName | — | `public string PlaceName { get ; set ; }` |
| Property | TimeZone | — | `public double TimeZone { get ; set ; }` |
| Property | WeatherStationName | — | `public string WeatherStationName { get ; }` |