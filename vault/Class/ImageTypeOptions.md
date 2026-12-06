---
type: ImageTypeOptions
namespace: Autodesk.Revit.DB
version: 2026
members: 14
tags: [revit-api, class]
---

# ImageTypeOptions

`Autodesk.Revit.DB.ImageTypeOptions` · Revit 2026 · 14 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | ImageTypeOptions | — | `` |
| Constructor | ImageTypeOptions(ExternalResourceReference, ImageTypeSource) | — | `public ImageTypeOptions ( ExternalResourceReference resourceReference , ImageTypeSource sourceType )` |
| Constructor | ImageTypeOptions(String, Boolean, ImageTypeSource) | — | `public ImageTypeOptions ( string path , bool useRelativePath , ImageTypeSource sourceType )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | IsValid | — | `public bool IsValid ( Document document )` |
| Method | SetExternalResourceReference | — | `public void SetExternalResourceReference ( ExternalResourceReference resourceReference )` |
| Method | SetPath | — | `` |
| Method | SetPath(String) | — | `public void SetPath ( string path )` |
| Method | SetPath(String, Boolean) | — | `public void SetPath ( string path , bool useRelativePath )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | PageNumber | — | `public int PageNumber { get ; set ; }` |
| Property | Path | — | `public string Path { get ; }` |
| Property | Resolution | — | `public double Resolution { get ; set ; }` |
| Property | SourceType | — | `public ImageTypeSource SourceType { get ; set ; }` |