---
type: ImportInstance
namespace: Autodesk.Revit.DB
version: 2026
members: 14
tags: [revit-api, class]
---

# ImportInstance

`Autodesk.Revit.DB.ImportInstance` · Revit 2026 · 14 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(Document, ElementId, View) | — | `public static ImportInstance Create ( Document document , ElementId typeId , View DBView )` |
| Method | Create(Document, View, ExternalResourceReference, DGNImportOptions, LinkLoadResult) | — | `public static ImportInstance Create ( Document document , View DBView , ExternalResourceReference resourceReference , DGNImportOptions options , out LinkLoadResult linkLoadResult )` |
| Method | Create(Document, View, ExternalResourceReference, DWGImportOptions, LinkLoadResult) | — | `public static ImportInstance Create ( Document document , View DBView , ExternalResourceReference resourceReference , DWGImportOptions options , out LinkLoadResult linkLoadResult )` |
| Method | Create(Document, View, ExternalResourceReference, ImportOptions3DM, LinkLoadResult) | — | `public static ImportInstance Create ( Document document , View DBView , ExternalResourceReference resourceReference , ImportOptions3DM options , out LinkLoadResult linkLoadResult )` |
| Method | Create(Document, View, ExternalResourceReference, OBJImportOptions, LinkLoadResult) | — | `public static ImportInstance Create ( Document document , View DBView , ExternalResourceReference resourceReference , OBJImportOptions options , out LinkLoadResult linkLoadResult )` |
| Method | Create(Document, View, ExternalResourceReference, SATImportOptions, LinkLoadResult) | — | `public static ImportInstance Create ( Document document , View DBView , ExternalResourceReference resourceReference , SATImportOptions options , out LinkLoadResult linkLoadResult )` |
| Method | Create(Document, View, ExternalResourceReference, SKPImportOptions, LinkLoadResult) | — | `public static ImportInstance Create ( Document document , View DBView , ExternalResourceReference resourceReference , SKPImportOptions options , out LinkLoadResult linkLoadResult )` |
| Method | Create(Document, View, ExternalResourceReference, STEPImportOptions, LinkLoadResult) | — | `public static ImportInstance Create ( Document document , View DBView , ExternalResourceReference resourceReference , STEPImportOptions options , out LinkLoadResult linkLoadResult )` |
| Method | Create(Document, View, ExternalResourceReference, STLImportOptions, LinkLoadResult) | — | `public static ImportInstance Create ( Document document , View DBView , ExternalResourceReference resourceReference , STLImportOptions options , out LinkLoadResult linkLoadResult )` |
| Method | Create(Document, View, String, DWGImportOptions, LinkLoadResult) | — | `public static ImportInstance Create ( Document document , View DBView , string path , DWGImportOptions options , out LinkLoadResult linkLoadResult )` |
| Method | GetVisibility | — | `public FamilyElementVisibility GetVisibility ()` |
| Method | SetVisibility | — | `public void SetVisibility ( FamilyElementVisibility visibility )` |
| Property | IsLinked | — | `public bool IsLinked { get ; }` |