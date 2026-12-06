---
type: IFCLevelInfo
namespace: Autodesk.Revit.DB.IFC
version: 2026
members: 9
tags: [revit-api, class]
---

# IFCLevelInfo

`Autodesk.Revit.DB.IFC.IFCLevelInfo` · Revit 2026 · 9 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `public static IFCLevelInfo Create ( IFCAnyHandle buildingStorey , IFCAnyHandle localPlacement , double height , double elevation , double scaleFactor , bool isPrimaryLevel )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetBuildingStorey | — | `public IFCAnyHandle GetBuildingStorey ()` |
| Method | GetLocalPlacement | — | `public IFCAnyHandle GetLocalPlacement ()` |
| Method | GetRelatedElements | — | `public ICollection < IFCAnyHandle > GetRelatedElements ()` |
| Method | GetRelatedProducts | — | `public ICollection < IFCAnyHandle > GetRelatedProducts ()` |
| Property | DistanceToNextLevel | — | `public double DistanceToNextLevel { get ; }` |
| Property | Elevation | — | `public double Elevation { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |