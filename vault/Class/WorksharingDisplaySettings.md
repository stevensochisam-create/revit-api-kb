---
type: WorksharingDisplaySettings
namespace: Autodesk.Revit.DB
version: 2026
members: 17
tags: [revit-api, class]
---

# WorksharingDisplaySettings

`Autodesk.Revit.DB.WorksharingDisplaySettings` · Revit 2026 · 17 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanUserHaveOverrides | — | `public bool CanUserHaveOverrides ( string username )` |
| Method | GetAllUsersWithGraphicOverrides | — | `public ICollection < string > GetAllUsersWithGraphicOverrides ()` |
| Method | GetGraphicOverrides | — | `` |
| Method | GetGraphicOverrides(CheckoutStatus) | — | `public WorksharingDisplayGraphicSettings GetGraphicOverrides ( CheckoutStatus ownershipStatus )` |
| Method | GetGraphicOverrides(ModelUpdatesStatus) | — | `public WorksharingDisplayGraphicSettings GetGraphicOverrides ( ModelUpdatesStatus statusInCentral )` |
| Method | GetGraphicOverrides(String) | — | `public WorksharingDisplayGraphicSettings GetGraphicOverrides ( string username )` |
| Method | GetGraphicOverrides(WorksetId) | — | `public WorksharingDisplayGraphicSettings GetGraphicOverrides ( WorksetId worksetId )` |
| Method | GetOrCreateWorksharingDisplaySettings | — | `public static WorksharingDisplaySettings GetOrCreateWorksharingDisplaySettings ( Document doc )` |
| Method | GetRemovedUsers | — | `public ICollection < string > GetRemovedUsers ()` |
| Method | RemoveUsers | — | `public void RemoveUsers ( Document document , ICollection < string > usersToRemove , out ICollection < string > usersActuallyRemoved )` |
| Method | RestoreUsers | — | `public int RestoreUsers ( ICollection < string > usersToRestore )` |
| Method | SetGraphicOverrides | — | `` |
| Method | SetGraphicOverrides(CheckoutStatus, WorksharingDisplayGraphicSettings) | — | `public void SetGraphicOverrides ( CheckoutStatus status , WorksharingDisplayGraphicSettings overrides )` |
| Method | SetGraphicOverrides(ModelUpdatesStatus, WorksharingDisplayGraphicSettings) | — | `public void SetGraphicOverrides ( ModelUpdatesStatus status , WorksharingDisplayGraphicSettings overrides )` |
| Method | SetGraphicOverrides(String, WorksharingDisplayGraphicSettings) | — | `public void SetGraphicOverrides ( string username , WorksharingDisplayGraphicSettings overrides )` |
| Method | SetGraphicOverrides(WorksetId, WorksharingDisplayGraphicSettings) | — | `public void SetGraphicOverrides ( WorksetId worksetId , WorksharingDisplayGraphicSettings overrides )` |
| Method | UserHasGraphicOverrides | — | `public bool UserHasGraphicOverrides ( string username )` |