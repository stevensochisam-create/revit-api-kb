---
type: IFCParameterTemplate
namespace: Autodesk.Revit.DB
version: 2026
members: 41
tags: [revit-api, class]
---

# IFCParameterTemplate

`Autodesk.Revit.DB.IFCParameterTemplate` · Revit 2026 · 41 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | IFCParameterTemplate | — | `public IFCParameterTemplate ( Document document )` |
| Method | AddPropertyMappingInfo | — | `public void AddPropertyMappingInfo ( PropertySetupType propertySetupType , string propertySetName , IFCPropertyMappingInfo propertyMappingInfo )` |
| Method | AddPropertySet | — | `public void AddPropertySet ( PropertySetupType propertySetupType , bool exportFlag , string propertySetName )` |
| Method | ClearPropertySets | — | `public void ClearPropertySets ( PropertySetupType propertySetupType )` |
| Method | CopyPropertySet | — | `public void CopyPropertySet ( PropertySetupType propertySetupType , string propertySetName , string propertySetCopyName )` |
| Method | CopyTemplate | — | `public IFCParameterTemplate CopyTemplate ( Document document , string copyTemplateName )` |
| Method | Create | — | `public static IFCParameterTemplate Create ( Document document , string name )` |
| Method | ExportPropertySetupToFile | — | `public void ExportPropertySetupToFile ( PropertySetupType propertySetupType , string fileName )` |
| Method | ExportToFile | — | `public void ExportToFile ( string fileName )` |
| Method | FindByName | — | `public static IFCParameterTemplate FindByName ( Document document , string name )` |
| Method | FindPropertyMappingInfo | — | `` |
| Method | FindPropertyMappingInfo(PropertySetupType, String, ElementId) | — | `public IFCPropertyMappingInfo FindPropertyMappingInfo ( PropertySetupType propertySetupType , string propertySetName , ElementId revitPropertyId )` |
| Method | FindPropertyMappingInfo(PropertySetupType, String, String) | — | `public IFCPropertyMappingInfo FindPropertyMappingInfo ( PropertySetupType propertySetupType , string propertySetName , string propertyName )` |
| Method | GetActiveTemplate | — | `public static IFCParameterTemplate GetActiveTemplate ( Document document )` |
| Method | GetOrCreateInSessionTemplate | — | `public static IFCParameterTemplate GetOrCreateInSessionTemplate ( Document document )` |
| Method | GetPropertyMappingInfos | — | `public IList < IFCPropertyMappingInfo > GetPropertyMappingInfos ( PropertySetupType propertySetupType , string propertySetName , PropertySelectionType propertySelectionType )` |
| Method | GetPropertySetApplicableEntities | — | `public IList < string > GetPropertySetApplicableEntities ( PropertySetupType propertySetupType , string propertySetName )` |
| Method | GetPropertySetNames | — | `public IList < string > GetPropertySetNames ( PropertySetupType propertySetupType , PropertySelectionType propertySelectionType )` |
| Method | ImportFromFile | — | `public static IFCParameterTemplate ImportFromFile ( Document document , string fileName , string templateName )` |
| Method | ImportPropertySetupFromFile | — | `public void ImportPropertySetupFromFile ( string fileName )` |
| Method | IsExportingPropertySet | — | `public bool IsExportingPropertySet ( PropertySetupType propertySetupType , string propertySetName )` |
| Method | IsInSessionTemplate | — | `public bool IsInSessionTemplate ()` |
| Method | IsPropertySetAMemberOfTemplate | — | `public bool IsPropertySetAMemberOfTemplate ( PropertySetupType propertySetupType , string propertySetName )` |
| Method | IsValidName | — | `public static bool IsValidName ( Document document , string name )` |
| Method | ListNames | — | `public static IList < string > ListNames ( Document document )` |
| Method | RemovePropertyMappingInfo | — | `` |
| Method | RemovePropertyMappingInfo(PropertySetupType, String, ElementId) | — | `public void RemovePropertyMappingInfo ( PropertySetupType propertySetupType , string propertySetName , ElementId revitPropertyId )` |
| Method | RemovePropertyMappingInfo(PropertySetupType, String, String) | — | `public void RemovePropertyMappingInfo ( PropertySetupType propertySetupType , string propertySetName , string propertyName )` |
| Method | RemovePropertySet | — | `public void RemovePropertySet ( PropertySetupType propertySetupType , string propertySetName )` |
| Method | ResetActiveTemplate | — | `public static void ResetActiveTemplate ( Document document )` |
| Method | SetActiveTemplate | — | `public void SetActiveTemplate ()` |
| Method | SetInSessionTemplateDocument | — | `public void SetInSessionTemplateDocument ( Document document )` |
| Method | SetPropertySetApplicableEntities | — | `public void SetPropertySetApplicableEntities ( PropertySetupType propertySetupType , string propertySetName , IList < string > applicableEntities )` |
| Method | SetPropertySetExportingFlag | — | `public void SetPropertySetExportingFlag ( PropertySetupType propertySetupType , string propertySetName , bool exportFlag )` |
| Property | ExportIFCBaseQuantities | — | `public bool ExportIFCBaseQuantities { get ; set ; }` |
| Property | ExportIFCCommonPropertySets | — | `public bool ExportIFCCommonPropertySets { get ; set ; }` |
| Property | ExportRevitElementParameters | — | `public bool ExportRevitElementParameters { get ; set ; }` |
| Property | ExportRevitMaterialParameters | — | `public bool ExportRevitMaterialParameters { get ; set ; }` |
| Property | ExportRevitSchedules | — | `public bool ExportRevitSchedules { get ; set ; }` |
| Property | ExportUserDefinedPropertySets | — | `public bool ExportUserDefinedPropertySets { get ; set ; }` |
| Property | IsValidParameterMappingFile | — | `public bool IsValidParameterMappingFile { get ; set ; }` |