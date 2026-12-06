---
type: ScheduleField
namespace: Autodesk.Revit.DB
version: 2026
members: 42
tags: [revit-api, class]
---

# ScheduleField

`Autodesk.Revit.DB.ScheduleField` · Revit 2026 · 42 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanDisplayMinMax | — | `public bool CanDisplayMinMax ()` |
| Method | CanTotal | — | `public bool CanTotal ()` |
| Method | CanTotalByAssemblyType | — | `public bool CanTotalByAssemblyType ()` |
| Method | CreatesCircularReferences | — | `public bool CreatesCircularReferences ( ScheduleFieldId fieldId )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetCombinedParameters | — | `public IList < TableCellCombinedParameterData > GetCombinedParameters ()` |
| Method | GetCustomFieldData | — | `public CustomFieldData GetCustomFieldData ()` |
| Method | GetFormatOptions | — | `public FormatOptions GetFormatOptions ()` |
| Method | GetName | — | `public string GetName ()` |
| Method | GetSchedulableField | — | `public SchedulableField GetSchedulableField ()` |
| Method | GetSpecTypeId | — | `public ForgeTypeId GetSpecTypeId ()` |
| Method | GetStyle | — | `public TableCellStyle GetStyle ()` |
| Method | IsValidCombinedParameters | — | `public bool IsValidCombinedParameters ( IList < TableCellCombinedParameterData > data )` |
| Method | ResetOverride | — | `public void ResetOverride ()` |
| Method | SetCombinedParameters | — | `public void SetCombinedParameters ( IList < TableCellCombinedParameterData > data )` |
| Method | SetFormatOptions | — | `public void SetFormatOptions ( FormatOptions formatOptions )` |
| Method | SetStyle | — | `public void SetStyle ( TableCellStyle style )` |
| Property | ColumnHeading | — | `public string ColumnHeading { get ; set ; }` |
| Property | Definition | — | `public ScheduleDefinition Definition { get ; }` |
| Property | DisplayType | — | `public ScheduleFieldDisplayType DisplayType { get ; set ; }` |
| Property | FieldId | — | `public ScheduleFieldId FieldId { get ; }` |
| Property | FieldIndex | — | `public int FieldIndex { get ; }` |
| Property | FieldType | — | `public ScheduleFieldType FieldType { get ; }` |
| Property | GridColumnWidth | — | `public double GridColumnWidth { get ; set ; }` |
| Property | HasSchedulableField | — | `public bool HasSchedulableField { get ; }` |
| Property | HeadingOrientation | — | `public ScheduleHeadingOrientation HeadingOrientation { get ; set ; }` |
| Property | HorizontalAlignment | — | `public ScheduleHorizontalAlignment HorizontalAlignment { get ; set ; }` |
| Property | IsCalculatedField | — | `public bool IsCalculatedField { get ; }` |
| Property | IsCombinedParameterField | — | `public bool IsCombinedParameterField { get ; }` |
| Property | IsHidden | — | `public bool IsHidden { get ; set ; }` |
| Property | IsOverridden | — | `public bool IsOverridden { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | MultipleValuesCustomText | — | `public string MultipleValuesCustomText { get ; set ; }` |
| Property | MultipleValuesDisplayType | — | `public ScheduleFieldMultipleValuesDisplayType MultipleValuesDisplayType { get ; set ; }` |
| Property | MultipleValuesText | — | `public string MultipleValuesText { get ; }` |
| Property | ParameterId | — | `public ElementId ParameterId { get ; }` |
| Property | PercentageBy | — | `public ScheduleFieldId PercentageBy { get ; set ; }` |
| Property | PercentageOf | — | `public ScheduleFieldId PercentageOf { get ; set ; }` |
| Property | Schedule | — | `public ViewSchedule Schedule { get ; }` |
| Property | SheetColumnWidth | — | `public double SheetColumnWidth { get ; set ; }` |
| Property | TotalByAssemblyType | — | `public bool TotalByAssemblyType { get ; set ; }` |
| Property | VerticalAlignment | — | `public ScheduleVerticalAlignment VerticalAlignment { get ; set ; }` |