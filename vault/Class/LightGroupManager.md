---
type: LightGroupManager
namespace: Autodesk.Revit.DB.Lighting
version: 2026
members: 12
tags: [revit-api, class]
---

# LightGroupManager

`Autodesk.Revit.DB.Lighting.LightGroupManager` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CreateGroup | — | `public LightGroup CreateGroup ( string name )` |
| Method | DeleteGroup | — | `public void DeleteGroup ( ElementId groupId )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetGroups | — | `public IList < LightGroup > GetGroups ()` |
| Method | GetLightDimmer | — | `public double GetLightDimmer ( ElementId viewId , ElementId lightId )` |
| Method | GetLightGroupManager | — | `public static LightGroupManager GetLightGroupManager ( Document document )` |
| Method | IsLightGroupOn | — | `public bool IsLightGroupOn ( ElementId viewId , ElementId groupId )` |
| Method | IsLightOn | — | `public bool IsLightOn ( ElementId viewId , ElementId lightId )` |
| Method | SetLightDimmer | — | `public void SetLightDimmer ( ElementId viewId , ElementId lightId , double dimmingValue )` |
| Method | SetLightGroupOn | — | `public void SetLightGroupOn ( ElementId viewId , ElementId groupId , bool turnOn )` |
| Method | SetLightOn | — | `public void SetLightOn ( ElementId viewId , ElementId lightId , bool turnOn )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |