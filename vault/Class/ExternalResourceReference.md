---
type: ExternalResourceReference
namespace: Autodesk.Revit.DB
version: 2026
members: 14
tags: [revit-api, class]
---

# ExternalResourceReference

`Autodesk.Revit.DB.ExternalResourceReference` · Revit 2026 · 14 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | ExternalResourceReference | — | `` |
| Constructor | ExternalResourceReference(ExternalResourceReference) | — | `public ExternalResourceReference ( ExternalResourceReference other )` |
| Constructor | ExternalResourceReference(Guid, IDictionary<String, String>, String, String) | — | `public ExternalResourceReference ( Guid serverId , IDictionary < string , string > referenceInformation , string version , string inSessionPath )` |
| Method | CreateLocalResource | — | `public static ExternalResourceReference CreateLocalResource ( Document doc , ExternalResourceType resourceType , ModelPath path , PathType pathType )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetReferenceInformation | — | `public IDictionary < string , string > GetReferenceInformation ()` |
| Method | GetResourceShortDisplayName | — | `public string GetResourceShortDisplayName ()` |
| Method | GetResourceVersionStatus | — | `public ResourceVersionStatus GetResourceVersionStatus ()` |
| Method | HasValidDisplayPath | — | `public bool HasValidDisplayPath ()` |
| Method | IsValidReference | — | `public bool IsValidReference ( ExternalResourceType resourceType )` |
| Property | InSessionPath | — | `public string InSessionPath { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | ServerId | — | `public Guid ServerId { get ; }` |
| Property | Version | — | `public string Version { get ; }` |