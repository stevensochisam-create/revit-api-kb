---
type: FabricationService
namespace: Autodesk.Revit.DB
version: 2026
members: 17
tags: [revit-api, class]
---

# FabricationService

`Autodesk.Revit.DB.FabricationService` · Revit 2026 · 17 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetButton | — | `public FabricationServiceButton GetButton ( int paletteIndex , int buttonIndex )` |
| Method | GetButtonCount | — | `public int GetButtonCount ( int palette )` |
| Method | GetPaletteName | — | `public string GetPaletteName ( int palette )` |
| Method | IsCompatibleWith | — | `public bool IsCompatibleWith ( FabricationService otherService )` |
| Method | IsPaletteExcluded | — | `public bool IsPaletteExcluded ( int paletteIndex )` |
| Method | IsValidButtonIndex | — | `public bool IsValidButtonIndex ( int paletteIndex , int buttonIndex )` |
| Method | IsValidPaletteIndex | — | `public bool IsValidPaletteIndex ( int paletteIndex )` |
| Method | OverrideServiceButtonExclusion | — | `public void OverrideServiceButtonExclusion ( int paletteIndex , int buttonIndex , bool exclude )` |
| Method | ResetServiceExclusionOverrides | — | `public void ResetServiceExclusionOverrides ()` |
| Method | SetServicePaletteExclusions | — | `public bool SetServicePaletteExclusions ( IList < int > excludedPalettes )` |
| Property | Abbreviation | — | `public string Abbreviation { get ; }` |
| Property | FabricationSystemName | — | `public string FabricationSystemName { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | Name | — | `public string Name { get ; }` |
| Property | PaletteCount | — | `public int PaletteCount { get ; }` |
| Property | ServiceId | — | `public int ServiceId { get ; }` |