---
type: SiteSubRegion
namespace: Autodesk.Revit.DB.Architecture
version: 2026
members: 10
tags: [revit-api, class]
---

# SiteSubRegion

`Autodesk.Revit.DB.Architecture.SiteSubRegion` · Revit 2026 · 10 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(Document, IList<CurveLoop>) | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2024 with the introduction of the new Toposolid elements. It is recommended that Toposolid elements should be used in place of TopographySurface elements.")] publi` |
| Method | Create(Document, IList<CurveLoop>, ElementId) | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2024 with the introduction of the new Toposolid elements. It is recommended that Toposolid elements should be used in place of TopographySurface elements.")] publi` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetBoundary | — | `public IList < CurveLoop > GetBoundary ()` |
| Method | IsValidBoundary | — | `public static bool IsValidBoundary ( IList < CurveLoop > curveLoops )` |
| Method | SetBoundary | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2024 with the introduction of the new Toposolid elements. It is recommended that TopographySurface elements should be converted to Toposolid elements to enable bet` |
| Property | HostId | — | `public ElementId HostId { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | TopographySurface | — | `public TopographySurface TopographySurface { get ; }` |