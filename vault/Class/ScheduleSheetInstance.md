---
type: ScheduleSheetInstance
namespace: Autodesk.Revit.DB
version: 2026
members: 8
tags: [revit-api, class]
---

# ScheduleSheetInstance

`Autodesk.Revit.DB.ScheduleSheetInstance` · Revit 2026 · 8 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(Document, ElementId, ElementId, XYZ) | — | `public static ScheduleSheetInstance Create ( Document document , ElementId viewSheetId , ElementId scheduleId , XYZ origin )` |
| Method | Create(Document, ElementId, ElementId, XYZ, Int32) | — | `public static ScheduleSheetInstance Create ( Document document , ElementId viewSheetId , ElementId scheduleId , XYZ origin , int segmentIndex )` |
| Property | IsTitleblockRevisionSchedule | — | `public bool IsTitleblockRevisionSchedule { get ; }` |
| Property | Point | — | `public XYZ Point { get ; set ; }` |
| Property | Rotation | — | `public ViewportRotation Rotation { get ; set ; }` |
| Property | ScheduleId | — | `public ElementId ScheduleId { get ; }` |
| Property | SegmentIndex | — | `public int SegmentIndex { get ; set ; }` |