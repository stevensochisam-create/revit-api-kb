---
type: MassLevelData
namespace: Autodesk.Revit.DB.Analysis
version: 2026
members: 13
tags: [revit-api, class]
---

# MassLevelData

`Autodesk.Revit.DB.Analysis.MassLevelData` · Revit 2026 · 13 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | IsEmpty | — | `public bool IsEmpty ()` |
| Method | IsMassFamilyInstance | — | `public static bool IsMassFamilyInstance ( Document document , ElementId id )` |
| Method | IsValidConceptualConstructionTypeElement | — | `public bool IsValidConceptualConstructionTypeElement ( ElementId id )` |
| Property | ConceptualConstructionId | — | `public ElementId ConceptualConstructionId { get ; set ; }` |
| Property | ConceptualConstructionIsByEnergyData | — | `public bool ConceptualConstructionIsByEnergyData { get ; set ; }` |
| Property | MaterialId | — | `public ElementId MaterialId { get ; set ; }` |
| Property | MaterialType | — | `public MassSurfaceDataMaterialType MaterialType { get ; set ; }` |
| Property | NExteriorSurfaceArea | — | `public double NExteriorSurfaceArea { get ; }` |
| Property | NLevelFafArea | — | `public double NLevelFafArea { get ; }` |
| Property | NLevelPerimeter | — | `public double NLevelPerimeter { get ; }` |
| Property | NVolume | — | `public double NVolume { get ; }` |
| Property | OwningMassId | — | `public ElementId OwningMassId { get ; }` |
| Property | StrUsage | — | `public string StrUsage { get ; set ; }` |