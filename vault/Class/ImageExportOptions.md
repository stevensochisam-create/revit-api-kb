---
type: ImageExportOptions
namespace: Autodesk.Revit.DB
version: 2026
members: 19
tags: [revit-api, class]
---

# ImageExportOptions

`Autodesk.Revit.DB.ImageExportOptions` · Revit 2026 · 19 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | ImageExportOptions | — | `public ImageExportOptions ()` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetFileName | — | `public static string GetFileName ( Document aDoc , ElementId dbViewId )` |
| Method | GetViewsAndSheets | — | `public IList < ElementId > GetViewsAndSheets ()` |
| Method | IsValidFileName | — | `public static bool IsValidFileName ( string filePath )` |
| Method | IsValidForSaveToProjectAsImage | — | `public static bool IsValidForSaveToProjectAsImage ( ImageExportOptions options , Document doc )` |
| Method | SetViewsAndSheets | — | `public void SetViewsAndSheets ( IList < ElementId > viewsAndSheets )` |
| Property | ExportRange | — | `public ExportRange ExportRange { get ; set ; }` |
| Property | FilePath | — | `public string FilePath { get ; set ; }` |
| Property | FitDirection | — | `public FitDirectionType FitDirection { get ; set ; }` |
| Property | HLRandWFViewsFileType | — | `public ImageFileType HLRandWFViewsFileType { get ; set ; }` |
| Property | ImageResolution | — | `public ImageResolution ImageResolution { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | PixelSize | — | `public int PixelSize { get ; set ; }` |
| Property | ShadowViewsFileType | — | `public ImageFileType ShadowViewsFileType { get ; set ; }` |
| Property | ShouldCreateWebSite | — | `public bool ShouldCreateWebSite { get ; set ; }` |
| Property | ViewName | — | `public string ViewName { get ; set ; }` |
| Property | Zoom | — | `public int Zoom { get ; set ; }` |
| Property | ZoomType | — | `public ZoomFitType ZoomType { get ; set ; }` |