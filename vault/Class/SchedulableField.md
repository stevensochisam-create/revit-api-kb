---
type: SchedulableField
namespace: Autodesk.Revit.DB
version: 2026
members: 13
tags: [revit-api, class]
---

# SchedulableField

`Autodesk.Revit.DB.SchedulableField` · Revit 2026 · 13 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | SchedulableField | — | `` |
| Constructor | SchedulableField | — | `public SchedulableField ()` |
| Constructor | SchedulableField(Guid) | — | `public SchedulableField ( Guid customFieldId )` |
| Constructor | SchedulableField(ScheduleFieldType) | — | `public SchedulableField ( ScheduleFieldType fieldType )` |
| Constructor | SchedulableField(ScheduleFieldType, ElementId) | — | `public SchedulableField ( ScheduleFieldType fieldType , ElementId parameterId )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | Equals | — | `public override bool Equals ( Object obj )` |
| Method | GetCustomFieldData | — | `public CustomFieldData GetCustomFieldData ()` |
| Method | GetHashCode | — | `public override int GetHashCode ()` |
| Method | GetName | — | `public string GetName ( Document document )` |
| Property | FieldType | — | `public ScheduleFieldType FieldType { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | ParameterId | — | `public ElementId ParameterId { get ; set ; }` |