---
type: GenericZone
namespace: Autodesk.Revit.DB.Analysis
version: 2026
members: 17
tags: [revit-api, class]
---

# GenericZone

`Autodesk.Revit.DB.Analysis.GenericZone` · Revit 2026 · 17 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddSpaces | — | `public void AddSpaces ( ISet < ElementId > spaceIds )` |
| Method | ConvertSpaceBasedToSketchBased | — | `public void ConvertSpaceBasedToSketchBased ( ElementId typeId )` |
| Method | Create | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Prefer createSketchBased instead.")] public static GenericZone Create ( Document doc , string name , GenericZo` |
| Method | CreateSketchBased | — | `public static GenericZone CreateSketchBased ( Document doc , ElementId typeId , string name , GenericZoneDomainData domainData , ElementId levelId , IList < CurveLoop > curveLoops )` |
| Method | CreateSpaceBased | — | `public static GenericZone CreateSpaceBased ( Document doc , ElementId typeId , string name , GenericZoneDomainData domainData , ElementId levelId , ISet < ElementId > spaceIds )` |
| Method | GetBoundaries | — | `public IList < CurveLoop > GetBoundaries ()` |
| Method | GetDomainData | — | `public GenericZoneDomainData GetDomainData ()` |
| Method | GetSketchId | — | `public ElementId GetSketchId ()` |
| Method | GetSpaceIds | — | `public ISet < ElementId > GetSpaceIds ()` |
| Method | RemoveSpaces | — | `public void RemoveSpaces ( ISet < ElementId > spaceIds )` |
| Property | Area | — | `public double Area { get ; }` |
| Property | GeometricDefinition | — | `public ZoneGeometricDefinition GeometricDefinition { get ; }` |
| Property | LevelOffset | — | `public double LevelOffset { get ; set ; }` |
| Property | OccupiedArea | — | `public double OccupiedArea { get ; }` |
| Property | OccupiedVolume | — | `public double OccupiedVolume { get ; }` |
| Property | Perimeter | — | `public double Perimeter { get ; }` |
| Property | Volume | — | `public double Volume { get ; }` |