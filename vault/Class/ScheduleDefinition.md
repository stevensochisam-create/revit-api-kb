---
type: ScheduleDefinition
namespace: Autodesk.Revit.DB
version: 2026
members: 78
tags: [revit-api, class]
---

# ScheduleDefinition

`Autodesk.Revit.DB.ScheduleDefinition` · Revit 2026 · 78 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddEmbeddedSchedule | — | `public void AddEmbeddedSchedule ( ElementId categoryId )` |
| Method | AddField | — | `` |
| Method | AddField(SchedulableField) | — | `public ScheduleField AddField ( SchedulableField schedulableField )` |
| Method | AddField(ScheduleFieldType) | — | `public ScheduleField AddField ( ScheduleFieldType fieldType )` |
| Method | AddField(ScheduleFieldType, ElementId) | — | `public ScheduleField AddField ( ScheduleFieldType fieldType , ElementId parameterId )` |
| Method | AddFilter | — | `public void AddFilter ( ScheduleFilter filter )` |
| Method | AddSortGroupField | — | `public void AddSortGroupField ( ScheduleSortGroupField sortGroupField )` |
| Method | CanFilter | — | `public bool CanFilter ()` |
| Method | CanFilterByGlobalParameters | — | `public bool CanFilterByGlobalParameters ( ScheduleFieldId fieldId )` |
| Method | CanFilterByParameterExistence | — | `public bool CanFilterByParameterExistence ( ScheduleFieldId fieldId )` |
| Method | CanFilterBySubstring | — | `public bool CanFilterBySubstring ( ScheduleFieldId fieldId )` |
| Method | CanFilterByValue | — | `public bool CanFilterByValue ( ScheduleFieldId fieldId )` |
| Method | CanFilterByValuePresence | — | `public bool CanFilterByValuePresence ( ScheduleFieldId fieldId )` |
| Method | CanHaveEmbeddedSchedule | — | `public bool CanHaveEmbeddedSchedule ()` |
| Method | CanIncludeLinkedFiles | — | `public bool CanIncludeLinkedFiles ()` |
| Method | CanSortByField | — | `public bool CanSortByField ( ScheduleFieldId fieldId )` |
| Method | ClearFields | — | `public void ClearFields ()` |
| Method | ClearFilters | — | `public void ClearFilters ()` |
| Method | ClearSortGroupFields | — | `public void ClearSortGroupFields ()` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetField | — | `` |
| Method | GetField(Int32) | — | `public ScheduleField GetField ( int index )` |
| Method | GetField(ScheduleFieldId) | — | `public ScheduleField GetField ( ScheduleFieldId fieldId )` |
| Method | GetFieldCount | — | `public int GetFieldCount ()` |
| Method | GetFieldId | — | `public ScheduleFieldId GetFieldId ( int index )` |
| Method | GetFieldIndex | — | `public int GetFieldIndex ( ScheduleFieldId fieldId )` |
| Method | GetFieldOrder | — | `public IList < ScheduleFieldId > GetFieldOrder ()` |
| Method | GetFilter | — | `public ScheduleFilter GetFilter ( int index )` |
| Method | GetFilterCount | — | `public int GetFilterCount ()` |
| Method | GetFilters | — | `public IList < ScheduleFilter > GetFilters ()` |
| Method | GetSchedulableFields | — | `public IList < SchedulableField > GetSchedulableFields ()` |
| Method | GetSortGroupField | — | `public ScheduleSortGroupField GetSortGroupField ( int index )` |
| Method | GetSortGroupFieldCount | — | `public int GetSortGroupFieldCount ()` |
| Method | GetSortGroupFields | — | `public IList < ScheduleSortGroupField > GetSortGroupFields ()` |
| Method | GetValidCategoriesForEmbeddedSchedule | — | `public ICollection < ElementId > GetValidCategoriesForEmbeddedSchedule ()` |
| Method | InsertCombinedParameterField | — | `public ScheduleField InsertCombinedParameterField ( IList < TableCellCombinedParameterData > data , string fieldName , int index )` |
| Method | InsertField | — | `` |
| Method | InsertField(SchedulableField, Int32) | — | `public ScheduleField InsertField ( SchedulableField schedulableField , int index )` |
| Method | InsertField(ScheduleFieldType, ElementId, Int32) | — | `public ScheduleField InsertField ( ScheduleFieldType fieldType , ElementId parameterId , int index )` |
| Method | InsertField(ScheduleFieldType, Int32) | — | `public ScheduleField InsertField ( ScheduleFieldType fieldType , int index )` |
| Method | InsertFilter | — | `public void InsertFilter ( ScheduleFilter filter , int index )` |
| Method | InsertSortGroupField | — | `public void InsertSortGroupField ( ScheduleSortGroupField sortGroupField , int index )` |
| Method | IsSchedulableField | — | `public bool IsSchedulableField ( SchedulableField schedulableField )` |
| Method | IsValidCategoryForEmbeddedSchedule | — | `public bool IsValidCategoryForEmbeddedSchedule ( ElementId categoryId )` |
| Method | IsValidCategoryForFilterBySheet | — | `public bool IsValidCategoryForFilterBySheet ()` |
| Method | IsValidCombinedParameters | — | `public bool IsValidCombinedParameters ( IList < TableCellCombinedParameterData > data )` |
| Method | IsValidFieldId | — | `public bool IsValidFieldId ( ScheduleFieldId fieldId )` |
| Method | IsValidFieldIndex | — | `public bool IsValidFieldIndex ( int index )` |
| Method | RemoveEmbeddedSchedule | — | `public void RemoveEmbeddedSchedule ()` |
| Method | RemoveField | — | `` |
| Method | RemoveField(Int32) | — | `public void RemoveField ( int index )` |
| Method | RemoveField(ScheduleFieldId) | — | `public void RemoveField ( ScheduleFieldId fieldId )` |
| Method | RemoveFilter | — | `public void RemoveFilter ( int index )` |
| Method | RemoveSortGroupField | — | `public void RemoveSortGroupField ( int index )` |
| Method | SetFieldOrder | — | `public void SetFieldOrder ( IList < ScheduleFieldId > fieldIds )` |
| Method | SetFilter | — | `public void SetFilter ( int index , ScheduleFilter filter )` |
| Method | SetFilters | — | `public void SetFilters ( IList < ScheduleFilter > filters )` |
| Method | SetSortGroupField | — | `public void SetSortGroupField ( int index , ScheduleSortGroupField sortGroupField )` |
| Method | SetSortGroupFields | — | `public void SetSortGroupFields ( IList < ScheduleSortGroupField > sortGroupFields )` |
| Property | AreaSchemeId | — | `public ElementId AreaSchemeId { get ; }` |
| Property | CategoryId | — | `public ElementId CategoryId { get ; }` |
| Property | EmbeddedDefinition | — | `public ScheduleDefinition EmbeddedDefinition { get ; }` |
| Property | FamilyId | — | `public ElementId FamilyId { get ; }` |
| Property | GrandTotalTitle | — | `public string GrandTotalTitle { get ; set ; }` |
| Property | HasEmbeddedSchedule | — | `public bool HasEmbeddedSchedule { get ; }` |
| Property | IncludeLinkedFiles | — | `public bool IncludeLinkedFiles { get ; set ; }` |
| Property | IsEmbedded | — | `public bool IsEmbedded { get ; }` |
| Property | IsFilteredBySheet | — | `public bool IsFilteredBySheet { get ; set ; }` |
| Property | IsItemized | — | `public bool IsItemized { get ; set ; }` |
| Property | IsKeySchedule | — | `public bool IsKeySchedule { get ; }` |
| Property | IsMaterialTakeoff | — | `public bool IsMaterialTakeoff { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | ShowGrandTotal | — | `public bool ShowGrandTotal { get ; set ; }` |
| Property | ShowGrandTotalCount | — | `public bool ShowGrandTotalCount { get ; set ; }` |
| Property | ShowGrandTotalTitle | — | `public bool ShowGrandTotalTitle { get ; set ; }` |
| Property | ShowGridLines | — | `public bool ShowGridLines { get ; set ; }` |
| Property | ShowHeaders | — | `public bool ShowHeaders { get ; set ; }` |
| Property | ShowTitle | — | `public bool ShowTitle { get ; set ; }` |