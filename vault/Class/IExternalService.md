---
type: IExternalService
namespace: Autodesk.Revit.DB.ExternalService
version: 2026
members: 8
tags: [revit-api, class]
---

# IExternalService

`Autodesk.Revit.DB.ExternalService.IExternalService` · Revit 2026 · 8 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Execute | — | `bool Execute ( IExternalServer server , Document document , IExternalData data )` |
| Method | GetDescription | — | `string GetDescription ()` |
| Method | GetName | — | `string GetName ()` |
| Method | GetServiceId | — | `ExternalServiceId GetServiceId ()` |
| Method | GetVendorId | — | `string GetVendorId ()` |
| Method | IsValidServer | — | `bool IsValidServer ( IExternalServer server )` |
| Method | OnServersChanged | — | `void OnServersChanged ( Document document , ServerChangeCause cause , IList < Guid > oldServers )` |
| Method | OnServersDisparity | — | `DisparityResponse OnServersDisparity ( Document document , IList < Guid > oldServers )` |