---
type: PanelScheduleSheetInstance
namespace: Autodesk.Revit.DB.Electrical
version: 2026
members: 5
tags: [revit-api, class]
---

# PanelScheduleSheetInstance

`Autodesk.Revit.DB.Electrical.PanelScheduleSheetInstance` · Revit 2026 · 5 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `public static PanelScheduleSheetInstance Create ( Document ADoc , ElementId scheduleId , View DBView )` |
| Method | GetSchedule | — | `public PanelScheduleView GetSchedule ()` |
| Method | SplitSegment | — | `public bool SplitSegment ( int iSeg )` |
| Property | Origin | — | `public XYZ Origin { get ; set ; }` |
| Property | ScheduleId | — | `public ElementId ScheduleId { get ; set ; }` |