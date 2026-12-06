---
type: IFCCategoryTemplate
namespace: Autodesk.Revit.DB
version: 2026
members: 22
tags: [revit-api, class]
---

# IFCCategoryTemplate

`Autodesk.Revit.DB.IFCCategoryTemplate` · Revit 2026 · 22 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | IFCCategoryTemplate | — | `public IFCCategoryTemplate ( Document document )` |
| Method | CopyTemplate | — | `public IFCCategoryTemplate CopyTemplate ( Document document , string copyTemplateName )` |
| Method | Create | — | `public static IFCCategoryTemplate Create ( Document document , string name )` |
| Method | ExportToFile | — | `public void ExportToFile ( Document document , string fileName )` |
| Method | FindByName | — | `public static IFCCategoryTemplate FindByName ( Document document , string name )` |
| Method | GetActiveTemplate | — | `public static IFCCategoryTemplate GetActiveTemplate ( Document document )` |
| Method | GetCategoryMappingTable | — | `public IDictionary < ExportIFCCategoryKey , ExportIFCCategoryInfo > GetCategoryMappingTable ( Document document )` |
| Method | GetMappingInfoById | — | `public ExportIFCCategoryInfo GetMappingInfoById ( Document document , ElementId categoryId , CustomSubCategoryId customSubCategoryId )` |
| Method | GetOrCreateInSessionTemplate | — | `public static IFCCategoryTemplate GetOrCreateInSessionTemplate ( Document document )` |
| Method | ImportFromFile | — | `public static IFCCategoryTemplate ImportFromFile ( Document document , string fileName , string templateName )` |
| Method | IsValidName | — | `public static bool IsValidName ( Document document , string name )` |
| Method | ListNames | — | `public static IList < string > ListNames ( Document document )` |
| Method | ResetActiveTemplate | — | `public static void ResetActiveTemplate ( Document document )` |
| Method | ResetCategoryToDefault | — | `public ExportIFCCategoryInfo ResetCategoryToDefault ( ExportIFCCategoryKey categoryKey )` |
| Method | SetActiveTemplate | — | `` |
| Method | SetActiveTemplate | — | `public void SetActiveTemplate ()` |
| Method | SetActiveTemplate(Document) | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit.")] public void SetActiveTemplate ( Document document )` |
| Method | SetMappingInfo | — | `` |
| Method | SetMappingInfo(ExportIFCCategoryKey, ExportIFCCategoryInfo) | — | `public void SetMappingInfo ( ExportIFCCategoryKey key , ExportIFCCategoryInfo info )` |
| Method | SetMappingInfo(IDictionary<ExportIFCCategoryKey, ExportIFCCategoryInfo>) | — | `public void SetMappingInfo ( IDictionary < ExportIFCCategoryKey , ExportIFCCategoryInfo > newMap )` |
| Method | UpdateCategoryList | — | `public void UpdateCategoryList ( Document document )` |
| Property | IsValidCategoryMappingFile | — | `public bool IsValidCategoryMappingFile { get ; set ; }` |