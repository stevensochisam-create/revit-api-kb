---
type: ReinforcementSettings
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 15
tags: [revit-api, class]
---

# ReinforcementSettings

`Autodesk.Revit.DB.Structure.ReinforcementSettings` · Revit 2026 · 15 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | GetFabricRoundingManager | — | `public FabricRoundingManager GetFabricRoundingManager ()` |
| Method | GetRebarRoundingManager | — | `public RebarRoundingManager GetRebarRoundingManager ()` |
| Method | GetReinforcementAbbreviationTag | — | `public string GetReinforcementAbbreviationTag ( ReinforcementAbbreviationTagType tagType )` |
| Method | GetReinforcementAbbreviationTags | — | `public IList < ReinforcementAbbreviationTag > GetReinforcementAbbreviationTags ( ReinforcementAbbreviationObjectType objectType )` |
| Method | GetReinforcementSettings | — | `public static ReinforcementSettings GetReinforcementSettings ( Document document )` |
| Method | IsEqual | — | `public bool IsEqual ( ReinforcementSettings other )` |
| Method | SetReinforcementAbbreviationTag | — | `public void SetReinforcementAbbreviationTag ( ReinforcementAbbreviationTagType tagType , string abbreviationTag )` |
| Property | HostStructuralRebar | — | `public bool HostStructuralRebar { get ; set ; }` |
| Property | NumberVaryingLengthRebarsIndividually | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. We suggest you use the 'NumberingMethod' property instead.")] public bool NumberVaryingLengthRebarsIndividuall` |
| Property | NumberingMethod | — | `public ReinforcementNumberingMethod NumberingMethod { get ; set ; }` |
| Property | RebarPresentationInSection | — | `public RebarPresentationMode RebarPresentationInSection { get ; set ; }` |
| Property | RebarPresentationInView | — | `public RebarPresentationMode RebarPresentationInView { get ; set ; }` |
| Property | RebarShapeDefinesEndTreatments | — | `public bool RebarShapeDefinesEndTreatments { get ; set ; }` |
| Property | RebarShapeDefinesHooks | — | `public bool RebarShapeDefinesHooks { get ; set ; }` |
| Property | RebarVaryingLengthNumberSuffix | — | `public string RebarVaryingLengthNumberSuffix { get ; set ; }` |