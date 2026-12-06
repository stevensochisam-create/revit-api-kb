---
type: ExternalResourceBrowserData
namespace: Autodesk.Revit.DB
version: 2026
members: 20
tags: [revit-api, class]
---

# ExternalResourceBrowserData

`Autodesk.Revit.DB.ExternalResourceBrowserData` · Revit 2026 · 20 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | ExternalResourceBrowserData | — | `public ExternalResourceBrowserData ( Document document , Guid serverId , string folderPath , ExternalResourceMatchOptions matchOptions )` |
| Method | AddResource | — | `` |
| Method | AddResource(String) | — | `public void AddResource ( string resourceName )` |
| Method | AddResource(String, IDictionary<String, String>) | — | `public void AddResource ( string resourceName , IDictionary < string , string > referenceInformation )` |
| Method | AddResource(String, String) | — | `public void AddResource ( string resourceName , string version )` |
| Method | AddResource(String, String, IDictionary<String, String>) | — | `public void AddResource ( string resourceName , string version , IDictionary < string , string > referenceInformation )` |
| Method | AddSubFolder | — | `` |
| Method | AddSubFolder(String) | — | `public void AddSubFolder ( string folderName )` |
| Method | AddSubFolder(String, String) | — | `public void AddSubFolder ( string folderName , string iconPath )` |
| Method | CallingDocumentHasModelPath | — | `public bool CallingDocumentHasModelPath ()` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetCallingDocumentModelPath | — | `public ModelPath GetCallingDocumentModelPath ()` |
| Method | GetMatchOptions | — | `public ExternalResourceMatchOptions GetMatchOptions ()` |
| Method | GetResources | — | `public IList < ExternalResourceReference > GetResources ()` |
| Method | GetSubFoldersData | — | `public IList < ExternalResourceSubFolder > GetSubFoldersData ()` |
| Method | IsValidFolderName | — | `public bool IsValidFolderName ( string folderName )` |
| Method | IsValidResourceName | — | `public bool IsValidResourceName ( string resourceName )` |
| Property | FolderPath | — | `public string FolderPath { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | ServerId | — | `public Guid ServerId { get ; }` |