---
type: FabricationNetworkChangeService
namespace: Autodesk.Revit.DB.Fabrication
version: 2026
members: 18
tags: [revit-api, class]
---

# FabricationNetworkChangeService

`Autodesk.Revit.DB.Fabrication.FabricationNetworkChangeService` · Revit 2026 · 18 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | FabricationNetworkChangeService | — | `public FabricationNetworkChangeService ( Document document )` |
| Method | ApplyChange | — | `public FabricationNetworkChangeServiceResult ApplyChange ()` |
| Method | ChangeService | — | `` |
| Method | ChangeService(ISet<ElementId>, Int32, Int32) | — | `public FabricationNetworkChangeServiceResult ChangeService ( ISet < ElementId > selection , int serviceId , int paletteId )` |
| Method | ChangeService(ISet<ElementId>, Int32, Int32, Boolean) | — | `public FabricationNetworkChangeServiceResult ChangeService ( ISet < ElementId > selection , int serviceId , int paletteId , bool restrictPalette )` |
| Method | ChangeSize | — | `public FabricationNetworkChangeServiceResult ChangeSize ( ISet < ElementId > selection , ISet < FabricationPartSizeMap > fabricationPartSizeMaps )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetElementsThatFailed | — | `public ISet < ElementId > GetElementsThatFailed ()` |
| Method | GetInLinePartTypes | — | `public ISet < ElementId > GetInLinePartTypes ()` |
| Method | GetMapOfAllSizesForStraights | — | `public ISet < FabricationPartSizeMap > GetMapOfAllSizesForStraights ()` |
| Method | GetStraightsThatWereNotChanged | — | `public ISet < ElementId > GetStraightsThatWereNotChanged ()` |
| Method | SetMapOfInLinePartTypes | — | `public void SetMapOfInLinePartTypes ( IDictionary < ElementId , ElementId > fabricationPartTypes )` |
| Method | SetMapOfSizesForStraights | — | `public void SetMapOfSizesForStraights ( ISet < FabricationPartSizeMap > fabricationPartSizeMaps )` |
| Method | SetPaletteId | — | `public void SetPaletteId ( int paletteId )` |
| Method | SetRestrictPalette | — | `public void SetRestrictPalette ( bool restrictPalette )` |
| Method | SetSelection | — | `public FabricationNetworkChangeServiceResult SetSelection ( ISet < ElementId > selection )` |
| Method | SetServiceId | — | `public void SetServiceId ( int serviceId )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |