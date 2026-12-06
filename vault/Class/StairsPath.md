---
type: StairsPath
namespace: Autodesk.Revit.DB.Architecture
version: 2026
members: 12
tags: [revit-api, class]
---

# StairsPath

`Autodesk.Revit.DB.Architecture.StairsPath` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanCreateOnMultistoryStairs | — | `public static bool CanCreateOnMultistoryStairs ( Document document , LinkElementId multistoryStairsId )` |
| Method | Create | — | `public static StairsPath Create ( Document document , LinkElementId stairsId , ElementId typeId , ElementId planViewId )` |
| Method | CreateOnMultistoryStairs | — | `public static IList < StairsPath > CreateOnMultistoryStairs ( Document document , LinkElementId multistoryStairsId , ElementId typeId )` |
| Property | DownText | — | `public string DownText { get ; set ; }` |
| Property | DownTextOffset | — | `public XYZ DownTextOffset { get ; set ; }` |
| Property | ShowDownText | — | `public bool ShowDownText { get ; set ; }` |
| Property | ShowUpText | — | `public bool ShowUpText { get ; set ; }` |
| Property | StairsId | — | `public LinkElementId StairsId { get ; }` |
| Property | StairsPathOffset | — | `public double StairsPathOffset { get ; set ; }` |
| Property | TextOrientation | — | `public StairsTextOrientation TextOrientation { get ; set ; }` |
| Property | UpText | — | `public string UpText { get ; set ; }` |
| Property | UpTextOffset | — | `public XYZ UpTextOffset { get ; set ; }` |