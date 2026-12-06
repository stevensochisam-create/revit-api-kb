---
type: RebarHostData
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 20
tags: [revit-api, class]
---

# RebarHostData

`Autodesk.Revit.DB.Structure.RebarHostData` · Revit 2026 · 20 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetAreaReinforcementsInHost | — | `public IList < AreaReinforcement > GetAreaReinforcementsInHost ()` |
| Method | GetCommonCoverType | — | `public RebarCoverType GetCommonCoverType ()` |
| Method | GetCoverType | — | `public RebarCoverType GetCoverType ( Reference face )` |
| Method | GetExposedFaces | — | `public IList < Reference > GetExposedFaces ()` |
| Method | GetFabricAreasInHost | — | `public IList < FabricArea > GetFabricAreasInHost ()` |
| Method | GetFabricSheetsInHost | — | `public IList < FabricSheet > GetFabricSheetsInHost ()` |
| Method | GetPathReinforcementsInHost | — | `public IList < PathReinforcement > GetPathReinforcementsInHost ()` |
| Method | GetRebarContainersInHost | — | `public IList < RebarContainer > GetRebarContainersInHost ()` |
| Method | GetRebarHostData | — | `public static RebarHostData GetRebarHostData ( Element host )` |
| Method | GetRebarHostDirectNeighbors | — | `public static ISet < ElementId > GetRebarHostDirectNeighbors ( Element hostElement )` |
| Method | GetRebarsInHost | — | `public IList < Rebar > GetRebarsInHost ()` |
| Method | IsFaceExposed | — | `public bool IsFaceExposed ( Reference face )` |
| Method | IsReferenceContainedByAValidHost | — | `public static bool IsReferenceContainedByAValidHost ( Document doc , Reference reference )` |
| Method | IsValidHost | — | `` |
| Method | IsValidHost | — | `public bool IsValidHost ()` |
| Method | IsValidHost(Element) | — | `public static bool IsValidHost ( Element element )` |
| Method | SetCommonCoverType | — | `public void SetCommonCoverType ( RebarCoverType coverType )` |
| Method | SetCoverType | — | `public void SetCoverType ( Reference face , RebarCoverType coverType )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |