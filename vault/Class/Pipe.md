---
type: Pipe
namespace: Autodesk.Revit.DB.Plumbing
version: 2026
members: 13
tags: [revit-api, class]
---

# Pipe

`Autodesk.Revit.DB.Plumbing.Pipe` · Revit 2026 · 13 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(Document, ElementId, ElementId, Connector, Connector) | — | `public static Pipe Create ( Document document , ElementId pipeTypeId , ElementId levelId , Connector startConnector , Connector endConnector )` |
| Method | Create(Document, ElementId, ElementId, Connector, XYZ) | — | `public static Pipe Create ( Document document , ElementId pipeTypeId , ElementId levelId , Connector startConnector , XYZ endPoint )` |
| Method | Create(Document, ElementId, ElementId, ElementId, XYZ, XYZ) | — | `public static Pipe Create ( Document document , ElementId systemTypeId , ElementId pipeTypeId , ElementId levelId , XYZ startPoint , XYZ endPoint )` |
| Method | CreatePlaceholder | — | `public static Pipe CreatePlaceholder ( Document document , ElementId systemTypeId , ElementId pipeTypeId , ElementId levelId , XYZ startPoint , XYZ endPoint )` |
| Method | IsPipeTypeId | — | `public static bool IsPipeTypeId ( Document document , ElementId pipeTypeId )` |
| Method | IsPipingConnector | — | `public static bool IsPipingConnector ( Connector connector )` |
| Method | IsPipingSystemTypeId | — | `public static bool IsPipingSystemTypeId ( Document document , ElementId systemTypeId )` |
| Method | SetSystemType | — | `public void SetSystemType ( ElementId systemTypeId )` |
| Property | FlowState | — | `public PipeFlowState FlowState { get ; }` |
| Property | IsPlaceholder | — | `public bool IsPlaceholder { get ; }` |
| Property | PipeSegment | — | `public PipeSegment PipeSegment { get ; }` |
| Property | PipeType | — | `public PipeType PipeType { get ; set ; }` |