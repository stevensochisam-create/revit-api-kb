---
type: MechanicalUtils
namespace: Autodesk.Revit.DB.Mechanical
version: 2026
members: 13
tags: [revit-api, class]
---

# MechanicalUtils

`Autodesk.Revit.DB.Mechanical.MechanicalUtils` · Revit 2026 · 13 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | BreakCurve | — | `public static ElementId BreakCurve ( Document document , ElementId ductId , XYZ ptBreak )` |
| Method | ConnectAirTerminalOnDuct | — | `public static bool ConnectAirTerminalOnDuct ( Document document , ElementId airTerminalId , ElementId ductCurveId )` |
| Method | ConnectDuctPlaceholdersAtCross | — | `` |
| Method | ConnectDuctPlaceholdersAtCross(Document, Connector, Connector, Connector, Connector) | — | `public static bool ConnectDuctPlaceholdersAtCross ( Document document , Connector connector1 , Connector connector2 , Connector connector3 , Connector connector4 )` |
| Method | ConnectDuctPlaceholdersAtCross(Document, ElementId, ElementId) | — | `public static bool ConnectDuctPlaceholdersAtCross ( Document document , ElementId placeholder1Id , ElementId placeholder2Id )` |
| Method | ConnectDuctPlaceholdersAtCross(Document, ElementId, ElementId, ElementId) | — | `public static bool ConnectDuctPlaceholdersAtCross ( Document document , ElementId placeholder1Id , ElementId placeholder2Id , ElementId placeholder3Id )` |
| Method | ConnectDuctPlaceholdersAtElbow | — | `` |
| Method | ConnectDuctPlaceholdersAtElbow(Document, Connector, Connector) | — | `public static bool ConnectDuctPlaceholdersAtElbow ( Document document , Connector connector1 , Connector connector2 )` |
| Method | ConnectDuctPlaceholdersAtElbow(Document, ElementId, ElementId) | — | `public static bool ConnectDuctPlaceholdersAtElbow ( Document document , ElementId placeholder1Id , ElementId placeholder2Id )` |
| Method | ConnectDuctPlaceholdersAtTee | — | `` |
| Method | ConnectDuctPlaceholdersAtTee(Document, Connector, Connector, Connector) | — | `public static bool ConnectDuctPlaceholdersAtTee ( Document document , Connector connector1 , Connector connector2 , Connector connector3 )` |
| Method | ConnectDuctPlaceholdersAtTee(Document, ElementId, ElementId) | — | `public static bool ConnectDuctPlaceholdersAtTee ( Document document , ElementId placeholder1Id , ElementId placeholder2Id )` |
| Method | ConvertDuctPlaceholders | — | `public static ICollection < ElementId > ConvertDuctPlaceholders ( Document document , ICollection < ElementId > placeholderIds )` |