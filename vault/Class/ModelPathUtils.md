---
type: ModelPathUtils
namespace: Autodesk.Revit.DB
version: 2026
members: 6
tags: [revit-api, class]
---

# ModelPathUtils

`Autodesk.Revit.DB.ModelPathUtils` · Revit 2026 · 6 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | ConvertCloudGUIDsToCloudPath | — | `public static ModelPath ConvertCloudGUIDsToCloudPath ( string region , Guid projectGuid , Guid modelGuid )` |
| Method | ConvertModelPathToUserVisiblePath | — | `public static string ConvertModelPathToUserVisiblePath ( ModelPath path )` |
| Method | ConvertUserVisiblePathToModelPath | — | `public static ModelPath ConvertUserVisiblePathToModelPath ( string strPath )` |
| Method | IsValidUserVisibleFullServerPath | — | `public static bool IsValidUserVisibleFullServerPath ( string strPath )` |
| Property | CloudRegionEMEA | — | `public static string CloudRegionEMEA { get ; }` |
| Property | CloudRegionUS | — | `public static string CloudRegionUS { get ; }` |