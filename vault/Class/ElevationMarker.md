---
type: ElevationMarker
namespace: Autodesk.Revit.DB
version: 2026
members: 10
tags: [revit-api, class]
---

# ElevationMarker

`Autodesk.Revit.DB.ElevationMarker` · Revit 2026 · 10 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CreateElevation | — | `public ViewSection CreateElevation ( Document document , ElementId viewPlanId , int index )` |
| Method | CreateElevationMarker | — | `public static ElevationMarker CreateElevationMarker ( Document document , ElementId viewFamilyTypeId , XYZ origin , int initialViewScale )` |
| Method | CreateReferenceElevation | — | `public void CreateReferenceElevation ( Document document , int index , ElementId viewIdToReference )` |
| Method | CreateReferenceElevationMarker | — | `public static ElevationMarker CreateReferenceElevationMarker ( Document document , ElementId viewFamilyTypeId , XYZ origin , ElementId viewPlanId )` |
| Method | GetViewId | — | `public ElementId GetViewId ( int index )` |
| Method | HasElevations | — | `public bool HasElevations ()` |
| Method | IsAvailableIndex | — | `public bool IsAvailableIndex ( int index )` |
| Property | CurrentViewCount | — | `public int CurrentViewCount { get ; }` |
| Property | IsReference | — | `public bool IsReference { get ; }` |
| Property | MaximumViewCount | — | `public int MaximumViewCount { get ; }` |