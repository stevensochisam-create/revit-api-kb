---
type: ExternalServiceRegistry
namespace: Autodesk.Revit.DB.ExternalService
version: 2026
members: 10
tags: [revit-api, class]
---

# ExternalServiceRegistry

`Autodesk.Revit.DB.ExternalService.ExternalServiceRegistry` · Revit 2026 · 10 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | ExecuteService | — | `` |
| Method | ExecuteService(Guid, Document, IExternalData) | — | `public static ExternalServiceResult ExecuteService ( Guid executionKey , Document document , IExternalData data )` |
| Method | ExecuteService(Guid, Guid, IExternalData) | — | `public static ExternalServiceResult ExecuteService ( Guid executionKey , Guid serverId , IExternalData data )` |
| Method | ExecuteService(Guid, IExternalData) | — | `public static ExternalServiceResult ExecuteService ( Guid executionKey , IExternalData data )` |
| Method | GetService | — | `public static ExternalService GetService ( ExternalServiceId serviceId )` |
| Method | GetServices | — | `public static IList < ExternalService > GetServices ()` |
| Method | RegisterService | — | `` |
| Method | RegisterService(IMultiServerService, ExternalServiceOptions, ExecutionPolicy) | — | `public static Guid RegisterService ( IMultiServerService service , ExternalServiceOptions options , ExecutionPolicy policy )` |
| Method | RegisterService(ISingleServerService, ExternalServiceOptions) | — | `public static Guid RegisterService ( ISingleServerService service , ExternalServiceOptions options )` |
| Method | RegisterService(ISingleServerService, Guid, ExternalServiceOptions) | — | `public static Guid RegisterService ( ISingleServerService service , Guid defaultServerId , ExternalServiceOptions options )` |