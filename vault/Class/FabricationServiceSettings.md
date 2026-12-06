---
type: FabricationServiceSettings
namespace: Autodesk.Revit.DB
version: 2026
members: 7
tags: [revit-api, class]
---

# FabricationServiceSettings

`Autodesk.Revit.DB.FabricationServiceSettings` · Revit 2026 · 7 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | GetFabricationServiceSettings | — | `public static FabricationServiceSettings GetFabricationServiceSettings ( Document doc )` |
| Method | GetFluidTemperature | — | `public double GetFluidTemperature ( FabricationService service )` |
| Method | GetFluidType | — | `public ElementId GetFluidType ( FabricationService service )` |
| Method | HasValidFluidSetting | — | `public bool HasValidFluidSetting ( FabricationService service )` |
| Method | RemoveFluidSetting | — | `public void RemoveFluidSetting ( FabricationService service )` |
| Method | SetFluidTypeAndTemperature | — | `public void SetFluidTypeAndTemperature ( FabricationService service , ElementId fluidId , double temperature )` |
| Property | AirFluidType | — | `public static ElementId AirFluidType { get ; }` |