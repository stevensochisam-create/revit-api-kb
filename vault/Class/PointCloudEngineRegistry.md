---
type: PointCloudEngineRegistry
namespace: Autodesk.Revit.DB.PointClouds
version: 2026
members: 4
tags: [revit-api, class]
---

# PointCloudEngineRegistry

`Autodesk.Revit.DB.PointClouds.PointCloudEngineRegistry` · Revit 2026 · 4 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | GetSupportedEngines | — | `public static IList < string > GetSupportedEngines ()` |
| Method | IsEngineFileBased | — | `public static bool IsEngineFileBased ( string identifier )` |
| Method | RegisterPointCloudEngine | — | `public static void RegisterPointCloudEngine ( string identifier , IPointCloudEngine engine , bool isFileBased )` |
| Method | UnregisterPointCloudEngine | — | `public static void UnregisterPointCloudEngine ( string identifier )` |