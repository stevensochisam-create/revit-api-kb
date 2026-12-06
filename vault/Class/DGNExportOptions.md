---
type: DGNExportOptions
namespace: Autodesk.Revit.DB
version: 2026
members: 11
tags: [revit-api, class]
---

# DGNExportOptions

`Autodesk.Revit.DB.DGNExportOptions` · Revit 2026 · 11 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | DGNExportOptions | — | `` |
| Constructor | DGNExportOptions | — | `public DGNExportOptions ()` |
| Constructor | DGNExportOptions(DGNExportOptions) | — | `public DGNExportOptions ( DGNExportOptions option )` |
| Method | GetExportLineweightTable | — | `public ExportLineweightTable GetExportLineweightTable ()` |
| Method | GetPredefinedOptions | — | `public static DGNExportOptions GetPredefinedOptions ( Document document , string setup )` |
| Method | GetPredefinedSetupNames | — | `public static IList < string > GetPredefinedSetupNames ( Document document )` |
| Method | SetExportLineweightTable | — | `public void SetExportLineweightTable ( ExportLineweightTable lineweightTable )` |
| Property | FileVersion | — | `public DGNFileFormat FileVersion { get ; set ; }` |
| Property | MergedViews | — | `public bool MergedViews { get ; set ; }` |
| Property | SeedName | — | `public string SeedName { get ; set ; }` |
| Property | WorkingUnits | — | `public bool WorkingUnits { get ; set ; }` |