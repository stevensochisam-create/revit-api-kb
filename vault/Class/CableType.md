---
type: CableType
namespace: Autodesk.Revit.DB.Electrical
version: 2026
members: 12
tags: [revit-api, class]
---

# CableType

`Autodesk.Revit.DB.Electrical.CableType` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `public static CableType Create ( Document document )` |
| Method | Duplicate | — | `` |
| Method | Duplicate | — | `public CableType Duplicate ()` |
| Method | GetCableTypeId | — | `public static ElementId GetCableTypeId ( Document document , string name )` |
| Method | GetCableTypeIds | — | `public static IList < ElementId > GetCableTypeIds ( Document document )` |
| Method | GetUsableCableSizeIds | — | `public IList < ElementId > GetUsableCableSizeIds ()` |
| Method | IsCableSizeUsable | — | `public bool IsCableSizeUsable ( ElementId cableSizeId )` |
| Method | SetCableSizeUsable | — | `public void SetCableSizeUsable ( ElementId cableSizeId , bool usable )` |
| Property | ConductorMaterial | — | `public ElementId ConductorMaterial { get ; set ; }` |
| Property | CoreType | — | `public CoreType CoreType { get ; set ; }` |
| Property | InsulationMaterial | — | `public ElementId InsulationMaterial { get ; set ; }` |
| Property | TemperatureRating | — | `public ElementId TemperatureRating { get ; set ; }` |