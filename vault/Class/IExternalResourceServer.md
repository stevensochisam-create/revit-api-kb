---
type: IExternalResourceServer
namespace: Autodesk.Revit.DB
version: 2026
members: 11
tags: [revit-api, class]
---

# IExternalResourceServer

`Autodesk.Revit.DB.IExternalResourceServer` · Revit 2026 · 11 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AreSameResources | — | `bool AreSameResources ( IDictionary < string , string > reference1 , IDictionary < string , string > reference2 )` |
| Method | GetIconPath | — | `string GetIconPath ()` |
| Method | GetInSessionPath | — | `string GetInSessionPath ( ExternalResourceReference reference , string originalDisplayPath )` |
| Method | GetInformationLink | — | `string GetInformationLink ()` |
| Method | GetResourceVersionStatus | — | `ResourceVersionStatus GetResourceVersionStatus ( ExternalResourceReference reference )` |
| Method | GetShortName | — | `string GetShortName ()` |
| Method | GetTypeSpecificServerOperations | — | `void GetTypeSpecificServerOperations ( ExternalResourceServerExtensions extensions )` |
| Method | IsResourceWellFormed | — | `bool IsResourceWellFormed ( ExternalResourceReference extRef )` |
| Method | LoadResource | — | `void LoadResource ( Guid loadRequestId , ExternalResourceType resourceType , ExternalResourceReference desiredResource , ExternalResourceLoadContext loadContext , ExternalResourceLoadContent loadResults )` |
| Method | SetupBrowserData | — | `void SetupBrowserData ( ExternalResourceBrowserData browseData )` |
| Method | SupportsExternalResourceType | — | `bool SupportsExternalResourceType ( ExternalResourceType type )` |