---
type: ScheduleFilter
namespace: Autodesk.Revit.DB
version: 2026
members: 26
tags: [revit-api, class]
---

# ScheduleFilter

`Autodesk.Revit.DB.ScheduleFilter` · Revit 2026 · 26 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | ScheduleFilter | — | `` |
| Constructor | ScheduleFilter | — | `public ScheduleFilter ()` |
| Constructor | ScheduleFilter(ScheduleFieldId, ScheduleFilterType) | — | `public ScheduleFilter ( ScheduleFieldId fieldId , ScheduleFilterType filterType )` |
| Constructor | ScheduleFilter(ScheduleFieldId, ScheduleFilterType, Double) | — | `public ScheduleFilter ( ScheduleFieldId fieldId , ScheduleFilterType filterType , double value )` |
| Constructor | ScheduleFilter(ScheduleFieldId, ScheduleFilterType, ElementId) | — | `public ScheduleFilter ( ScheduleFieldId fieldId , ScheduleFilterType filterType , ElementId value )` |
| Constructor | ScheduleFilter(ScheduleFieldId, ScheduleFilterType, Int32) | — | `public ScheduleFilter ( ScheduleFieldId fieldId , ScheduleFilterType filterType , int value )` |
| Constructor | ScheduleFilter(ScheduleFieldId, ScheduleFilterType, String) | — | `public ScheduleFilter ( ScheduleFieldId fieldId , ScheduleFilterType filterType , string value )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetDoubleValue | — | `public double GetDoubleValue ()` |
| Method | GetElementIdValue | — | `public ElementId GetElementIdValue ()` |
| Method | GetIntegerValue | — | `public int GetIntegerValue ()` |
| Method | GetStringValue | — | `public string GetStringValue ()` |
| Method | SetNullValue | — | `public void SetNullValue ()` |
| Method | SetValue | — | `` |
| Method | SetValue(Double) | — | `public void SetValue ( double value )` |
| Method | SetValue(ElementId) | — | `public void SetValue ( ElementId id )` |
| Method | SetValue(Int32) | — | `public void SetValue ( int value )` |
| Method | SetValue(String) | — | `public void SetValue ( string string )` |
| Property | FieldId | — | `public ScheduleFieldId FieldId { get ; set ; }` |
| Property | FilterType | — | `public ScheduleFilterType FilterType { get ; set ; }` |
| Property | IsDoubleValue | — | `public bool IsDoubleValue { get ; }` |
| Property | IsElementIdValue | — | `public bool IsElementIdValue { get ; }` |
| Property | IsIntegerValue | — | `public bool IsIntegerValue { get ; }` |
| Property | IsNullValue | — | `public bool IsNullValue { get ; }` |
| Property | IsStringValue | — | `public bool IsStringValue { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |