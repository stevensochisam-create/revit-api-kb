---
type: UpdaterRegistry
namespace: Autodesk.Revit.DB
version: 2026
members: 28
tags: [revit-api, class]
---

# UpdaterRegistry

`Autodesk.Revit.DB.UpdaterRegistry` · Revit 2026 · 28 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddTrigger | — | `` |
| Method | AddTrigger(UpdaterId, Document, ElementFilter, ChangeType) | — | `public static void AddTrigger ( UpdaterId id , Document document , ElementFilter filter , ChangeType change )` |
| Method | AddTrigger(UpdaterId, Document, ICollection<ElementId>, ChangeType) | — | `public static void AddTrigger ( UpdaterId id , Document document , ICollection < ElementId > elements , ChangeType change )` |
| Method | AddTrigger(UpdaterId, ElementFilter, ChangeType) | — | `public static void AddTrigger ( UpdaterId id , ElementFilter filter , ChangeType change )` |
| Method | DisableUpdater | — | `public static void DisableUpdater ( UpdaterId id )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | EnableUpdater | — | `public static void EnableUpdater ( UpdaterId id )` |
| Method | GetIsUpdaterOptional | — | `public static bool GetIsUpdaterOptional ( UpdaterId id )` |
| Method | GetRegisteredUpdaterInfos | — | `` |
| Method | GetRegisteredUpdaterInfos | — | `public static IList < UpdaterInfo > GetRegisteredUpdaterInfos ()` |
| Method | GetRegisteredUpdaterInfos(Document) | — | `public static IList < UpdaterInfo > GetRegisteredUpdaterInfos ( Document document )` |
| Method | IsUpdaterEnabled | — | `public static bool IsUpdaterEnabled ( UpdaterId id )` |
| Method | IsUpdaterRegistered | — | `` |
| Method | IsUpdaterRegistered(UpdaterId) | — | `public static bool IsUpdaterRegistered ( UpdaterId id )` |
| Method | IsUpdaterRegistered(UpdaterId, Document) | — | `public static bool IsUpdaterRegistered ( UpdaterId id , Document document )` |
| Method | RegisterUpdater | — | `` |
| Method | RegisterUpdater(IUpdater) | — | `public static void RegisterUpdater ( IUpdater updater )` |
| Method | RegisterUpdater(IUpdater, Boolean) | — | `public static void RegisterUpdater ( IUpdater updater , bool isOptional )` |
| Method | RegisterUpdater(IUpdater, Document) | — | `public static void RegisterUpdater ( IUpdater updater , Document document )` |
| Method | RegisterUpdater(IUpdater, Document, Boolean) | — | `public static void RegisterUpdater ( IUpdater updater , Document document , bool isOptional )` |
| Method | RemoveAllTriggers | — | `public static void RemoveAllTriggers ( UpdaterId id )` |
| Method | RemoveDocumentTriggers | — | `public static void RemoveDocumentTriggers ( UpdaterId id , Document document )` |
| Method | SetExecutionOrder | — | `public static void SetExecutionOrder ( UpdaterId first , UpdaterId second )` |
| Method | SetIsUpdaterOptional | — | `public static void SetIsUpdaterOptional ( UpdaterId id , bool isOptional )` |
| Method | UnregisterUpdater | — | `` |
| Method | UnregisterUpdater(UpdaterId) | — | `public static void UnregisterUpdater ( UpdaterId id )` |
| Method | UnregisterUpdater(UpdaterId, Document) | — | `public static void UnregisterUpdater ( UpdaterId id , Document document )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |