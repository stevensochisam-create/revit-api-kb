---
type: IFCFile
namespace: Autodesk.Revit.DB.IFC
version: 2026
members: 15
tags: [revit-api, class]
---

# IFCFile

`Autodesk.Revit.DB.IFC.IFCFile` · Revit 2026 · 15 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Close | — | `public void Close ()` |
| Method | Create | — | `public static IFCFile Create ( IFCFileModelOptions modelOptions )` |
| Method | CreateHeaderInstance | — | `public IFCAnyHandle CreateHeaderInstance ( string name )` |
| Method | CreateInstance | — | `public IFCAnyHandle CreateInstance ( string name )` |
| Method | CreateStyle | — | `` |
| Method | CreateStyle(ExporterIFC, IFCAnyHandle) | — | `public IFCAnyHandle CreateStyle ( ExporterIFC exporterIFC , IFCAnyHandle repItem )` |
| Method | CreateStyle(ExporterIFC, IFCAnyHandle, Color, ElementId) | — | `public IFCAnyHandle CreateStyle ( ExporterIFC exporterIFC , IFCAnyHandle repItem , Color color , ElementId fillPatternId )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetInstanceCount | — | `public int GetInstanceCount ( string entityName , bool includeSubTypes )` |
| Method | GetInstances | — | `public IList < IFCAnyHandle > GetInstances ( string entityName , bool includeSubTypes )` |
| Method | Read | — | `` |
| Method | Read(IFCFileReadOptions) | — | `public void Read ( IFCFileReadOptions readOptions )` |
| Method | Read(IFCFileReadOptions, Int32, Int32) | — | `public void Read ( IFCFileReadOptions readOptions , out int pNumErrors , out int pNumWarnings )` |
| Method | Write | — | `public void Write ( IFCFileWriteOptions writeOptions )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |