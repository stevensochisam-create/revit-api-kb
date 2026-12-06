---
type: ExternalService
namespace: Autodesk.Revit.DB.ExternalService
version: 2026
members: 17
tags: [revit-api, class]
---

# ExternalService

`Autodesk.Revit.DB.ExternalService.ExternalService` · Revit 2026 · 17 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddServer | — | `public void AddServer ( IExternalServer server )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetDefaultServerId | — | `public Guid GetDefaultServerId ()` |
| Method | GetOptions | — | `public ExternalServiceOptions GetOptions ()` |
| Method | GetPublicAccessKey | — | `public Guid GetPublicAccessKey ()` |
| Method | GetRegisteredServerIds | — | `public IList < Guid > GetRegisteredServerIds ()` |
| Method | GetServer | — | `public IExternalServer GetServer ( Guid serverId )` |
| Method | IsRegisteredServerId | — | `public bool IsRegisteredServerId ( Guid serverId )` |
| Method | RemoveServer | — | `public void RemoveServer ( Guid serverId )` |
| Property | Description | — | `public string Description { get ; }` |
| Property | IsSerializable | — | `public bool IsSerializable { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | Name | — | `public string Name { get ; }` |
| Property | NumberOfServers | — | `public int NumberOfServers { get ; }` |
| Property | ServiceId | — | `public ExternalServiceId ServiceId { get ; }` |
| Property | SupportActivation | — | `public bool SupportActivation { get ; }` |
| Property | VendorId | — | `public string VendorId { get ; }` |