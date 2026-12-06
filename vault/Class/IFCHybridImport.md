---
type: IFCHybridImport
namespace: Autodesk.Revit.DB.IFC
version: 2026
members: 11
tags: [revit-api, class]
---

# IFCHybridImport

`Autodesk.Revit.DB.IFC.IFCHybridImport` · Revit 2026 · 11 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | IFCHybridImport | — | `public IFCHybridImport ()` |
| Method | CreateMap | — | `public IDictionary < IFCGuidKey , ElementId > CreateMap ( Document doc , IList < ElementId > elementIds )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetIFCStepIdToElementIdMap | — | `public IDictionary < string , ElementId > GetIFCStepIdToElementIdMap ()` |
| Method | ImportElements | — | `` |
| Method | ImportElements(Document, String) | — | `[ ObsoleteAttribute ("This is deprecated in Revit 2026. Please use the importElements function with the IFCHybridImportOptions.")] public IList < ElementId > ImportElements ( Document doc , string file )` |
| Method | ImportElements(Document, String, IFCHybridImportOptions) | — | `public IList < ElementId > ImportElements ( Document doc , string file , IFCHybridImportOptions options )` |
| Method | UpdateElements | — | `` |
| Method | UpdateElements(Document, String) | — | `[ ObsoleteAttribute ("This is deprecated in Revit 2026. Please use the updateElements function with the IFCHybridImportOptions.")] public IList < ElementId > UpdateElements ( Document doc , string file )` |
| Method | UpdateElements(Document, String, IFCHybridImportOptions) | — | `public IList < ElementId > UpdateElements ( Document doc , string file , IFCHybridImportOptions options )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |