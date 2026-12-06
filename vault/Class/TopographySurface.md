---
type: TopographySurface
namespace: Autodesk.Revit.DB.Architecture
version: 2026
members: 25
tags: [revit-api, class]
---

# TopographySurface

`Autodesk.Revit.DB.Architecture.TopographySurface` · Revit 2026 · 25 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddPoints | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2024 with the introduction of the new Toposolid elements. It is recommended that TopographySurface elements should be converted to Toposolid elements to enable bet` |
| Method | ArePointsDistinct | — | `public static bool ArePointsDistinct ( IList < XYZ > points )` |
| Method | AsSiteSubRegion | — | `public SiteSubRegion AsSiteSubRegion ()` |
| Method | ChangePointElevation | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2024 with the introduction of the new Toposolid elements. It is recommended that TopographySurface elements should be converted to Toposolid elements to enable bet` |
| Method | ChangePointsElevation | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2024 with the introduction of the new Toposolid elements. It is recommended that TopographySurface elements should be converted to Toposolid elements to enable bet` |
| Method | ContainsPoint | — | `public bool ContainsPoint ( XYZ point )` |
| Method | Create | — | `` |
| Method | Create(Document, IList<XYZ>) | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2024 with the introduction of the new Toposolid elements. It is recommended that Toposolid elements should be used in place of TopographySurface elements.")] publi` |
| Method | Create(Document, IList<XYZ>, IList<PolymeshFacet>) | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2024 with the introduction of the new Toposolid elements. It is recommended that Toposolid elements should be used in place of TopographySurface elements.")] publi` |
| Method | DeletePoints | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2024 with the introduction of the new Toposolid elements. It is recommended that TopographySurface elements should be converted to Toposolid elements to enable bet` |
| Method | FindPoints | — | `public IList < XYZ > FindPoints ( Outline boundingBox )` |
| Method | GetBoundaryPoints | — | `public IList < XYZ > GetBoundaryPoints ()` |
| Method | GetHostedSubRegionIds | — | `public IList < ElementId > GetHostedSubRegionIds ()` |
| Method | GetInteriorPoints | — | `public IList < XYZ > GetInteriorPoints ()` |
| Method | GetPoints | — | `public IList < XYZ > GetPoints ()` |
| Method | IsBoundaryPoint | — | `public bool IsBoundaryPoint ( XYZ point )` |
| Method | IsValidFaceSet | — | `public static bool IsValidFaceSet ( IList < PolymeshFacet > facets , IList < XYZ > points )` |
| Method | IsValidRegion | — | `public static bool IsValidRegion ( IList < XYZ > points )` |
| Method | MovePoint | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2024 with the introduction of the new Toposolid elements. It is recommended that TopographySurface elements should be converted to Toposolid elements to enable bet` |
| Method | MovePoints | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2024 with the introduction of the new Toposolid elements. It is recommended that TopographySurface elements should be converted to Toposolid elements to enable bet` |
| Property | ArePointsEditable | — | `public bool ArePointsEditable { get ; }` |
| Property | AssociatedBuildingPadId | — | `public ElementId AssociatedBuildingPadId { get ; }` |
| Property | IsAssociatedWithBuildingPad | — | `public bool IsAssociatedWithBuildingPad { get ; }` |
| Property | IsSiteSubRegion | — | `public bool IsSiteSubRegion { get ; }` |
| Property | MaterialId | — | `public ElementId MaterialId { get ; set ; }` |