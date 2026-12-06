---
type: MultistoryStairs
namespace: Autodesk.Revit.DB.Architecture
version: 2026
members: 15
tags: [revit-api, class]
---

# MultistoryStairs

`Autodesk.Revit.DB.Architecture.MultistoryStairs` · Revit 2026 · 15 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanConnectLevel | — | `public bool CanConnectLevel ( ElementId levelId )` |
| Method | CanDisconnectLevel | — | `public bool CanDisconnectLevel ( ElementId levelId )` |
| Method | ConnectLevels | — | `public void ConnectLevels ( ISet < ElementId > levelIds )` |
| Method | Create | — | `public static MultistoryStairs Create ( Stairs stairs )` |
| Method | DisconnectLevels | — | `public void DisconnectLevels ( ISet < ElementId > levelIds )` |
| Method | GetAllConnectedLevels | — | `public ISet < ElementId > GetAllConnectedLevels ()` |
| Method | GetAllStairsIds | — | `public ISet < ElementId > GetAllStairsIds ()` |
| Method | GetStairsOnLevel | — | `public Stairs GetStairsOnLevel ( ElementId levelId )` |
| Method | GetStairsPlacementLevels | — | `public ISet < ElementId > GetStairsPlacementLevels ( Stairs stairs )` |
| Method | IsAcceptableForMultistoryStairs | — | `public static bool IsAcceptableForMultistoryStairs ( Stairs stairs )` |
| Method | IsPinned | — | `public bool IsPinned ( Stairs stairs )` |
| Method | Pin | — | `public Stairs Pin ( ElementId levelId )` |
| Method | Unpin | — | `public Stairs Unpin ( ElementId levelId )` |
| Property | ActualTreadDepth | — | `public double ActualTreadDepth { get ; set ; }` |
| Property | StandardStairsId | — | `public ElementId StandardStairsId { get ; }` |