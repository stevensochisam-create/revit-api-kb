---
type: PlumbingUtils
namespace: Autodesk.Revit.DB.Plumbing
version: 2026
members: 14
tags: [revit-api, class]
---

# PlumbingUtils

`Autodesk.Revit.DB.Plumbing.PlumbingUtils` · Revit 2026 · 14 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | BreakCurve | — | `public static ElementId BreakCurve ( Document document , ElementId pipeId , XYZ ptBreak )` |
| Method | ConnectPipePlaceholdersAtCross | — | `` |
| Method | ConnectPipePlaceholdersAtCross(Document, Connector, Connector, Connector, Connector) | — | `public static bool ConnectPipePlaceholdersAtCross ( Document document , Connector connector1 , Connector connector2 , Connector connector3 , Connector connector4 )` |
| Method | ConnectPipePlaceholdersAtCross(Document, ElementId, ElementId) | — | `public static bool ConnectPipePlaceholdersAtCross ( Document document , ElementId placeholder1Id , ElementId placeholder2Id )` |
| Method | ConnectPipePlaceholdersAtCross(Document, ElementId, ElementId, ElementId) | — | `public static bool ConnectPipePlaceholdersAtCross ( Document document , ElementId placeholder1Id , ElementId placeholder2Id , ElementId placeholder3Id )` |
| Method | ConnectPipePlaceholdersAtElbow | — | `` |
| Method | ConnectPipePlaceholdersAtElbow(Document, Connector, Connector) | — | `public static bool ConnectPipePlaceholdersAtElbow ( Document document , Connector connector1 , Connector connector2 )` |
| Method | ConnectPipePlaceholdersAtElbow(Document, ElementId, ElementId) | — | `public static bool ConnectPipePlaceholdersAtElbow ( Document document , ElementId placeholder1Id , ElementId placeholder2Id )` |
| Method | ConnectPipePlaceholdersAtTee | — | `` |
| Method | ConnectPipePlaceholdersAtTee(Document, Connector, Connector, Connector) | — | `public static bool ConnectPipePlaceholdersAtTee ( Document document , Connector connector1 , Connector connector2 , Connector connector3 )` |
| Method | ConnectPipePlaceholdersAtTee(Document, ElementId, ElementId) | — | `public static bool ConnectPipePlaceholdersAtTee ( Document document , ElementId placeholder1Id , ElementId placeholder2Id )` |
| Method | ConvertPipePlaceholders | — | `public static ICollection < ElementId > ConvertPipePlaceholders ( Document document , ICollection < ElementId > placeholderIds )` |
| Method | HasOpenConnector | — | `public static bool HasOpenConnector ( Document document , ElementId elemId )` |
| Method | PlaceCapOnOpenEnds | — | `public static void PlaceCapOnOpenEnds ( Document document , ElementId elemId , ElementId typeId )` |