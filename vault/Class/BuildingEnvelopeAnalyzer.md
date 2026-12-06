---
type: BuildingEnvelopeAnalyzer
namespace: Autodesk.Revit.DB.Analysis
version: 2026
members: 6
tags: [revit-api, class]
---

# BuildingEnvelopeAnalyzer

`Autodesk.Revit.DB.Analysis.BuildingEnvelopeAnalyzer` · Revit 2026 · 6 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `public static BuildingEnvelopeAnalyzer Create ( Document document , BuildingEnvelopeAnalyzerOptions options )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetBoundingElements | — | `public IList < LinkElementId > GetBoundingElements ()` |
| Method | GetBoundingElementsForSpaceVolume | — | `public IList < LinkElementId > GetBoundingElementsForSpaceVolume ( int spaceVolume )` |
| Method | GetCenterPointsForConnectedGridCellsInSpaceVolume | — | `public IList < XYZ > GetCenterPointsForConnectedGridCellsInSpaceVolume ( int spaceVolume )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |