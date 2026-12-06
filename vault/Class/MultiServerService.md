---
type: MultiServerService
namespace: Autodesk.Revit.DB.ExternalService
version: 2026
members: 8
tags: [revit-api, class]
---

# MultiServerService

`Autodesk.Revit.DB.ExternalService.MultiServerService` · Revit 2026 · 8 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | GetActiveServerIds | — | `` |
| Method | GetActiveServerIds | — | `public IList < Guid > GetActiveServerIds ()` |
| Method | GetActiveServerIds(Document) | — | `public IList < Guid > GetActiveServerIds ( Document document )` |
| Method | SetActiveServers | — | `` |
| Method | SetActiveServers(IList<Guid>) | — | `public void SetActiveServers ( IList < Guid > serverIds )` |
| Method | SetActiveServers(IList<Guid>, Document) | — | `public void SetActiveServers ( IList < Guid > serverIds , Document document )` |
| Method | SetServerState | — | `public bool SetServerState ( Guid serverId , Document document , bool bActive )` |
| Property | ExecutionPolicy | — | `public ExecutionPolicy ExecutionPolicy { get ; }` |