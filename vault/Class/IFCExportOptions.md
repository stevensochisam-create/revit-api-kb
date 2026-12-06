---
type: IFCExportOptions
namespace: Autodesk.Revit.DB
version: 2026
members: 13
tags: [revit-api, class]
---

# IFCExportOptions

`Autodesk.Revit.DB.IFCExportOptions` · Revit 2026 · 13 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | IFCExportOptions | — | `` |
| Constructor | IFCExportOptions | — | `public IFCExportOptions ()` |
| Constructor | IFCExportOptions(IFCExportOptions) | — | `public IFCExportOptions ( IFCExportOptions from )` |
| Method | AddOption | — | `public void AddOption ( string name , string value )` |
| Method | Assign | — | `public void Assign ( IFCExportOptions sourceOptions )` |
| Method | Dispose | — | `public void Dispose ()` |
| Property | ExportBaseQuantities | — | `public bool ExportBaseQuantities { get ; set ; }` |
| Property | FamilyMappingFile | — | `public string FamilyMappingFile { get ; set ; }` |
| Property | FileVersion | — | `public IFCVersion FileVersion { get ; set ; }` |
| Property | FilterViewId | — | `public ElementId FilterViewId { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | SpaceBoundaryLevel | — | `public int SpaceBoundaryLevel { get ; set ; }` |
| Property | WallAndColumnSplitting | — | `public bool WallAndColumnSplitting { get ; set ; }` |