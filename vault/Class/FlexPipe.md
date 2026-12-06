---
type: FlexPipe
namespace: Autodesk.Revit.DB.Plumbing
version: 2026
members: 10
tags: [revit-api, class]
---

# FlexPipe

`Autodesk.Revit.DB.Plumbing.FlexPipe` · Revit 2026 · 10 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(Document, ElementId, ElementId, ElementId, IList<XYZ>) | — | `public static FlexPipe Create ( Document document , ElementId systemTypeId , ElementId pipeTypeId , ElementId levelId , IList < XYZ > points )` |
| Method | Create(Document, ElementId, ElementId, ElementId, XYZ, XYZ, IList<XYZ>) | — | `public static FlexPipe Create ( Document document , ElementId systemTypeId , ElementId pipeTypeId , ElementId levelId , XYZ startTangent , XYZ endTangent , IList < XYZ > points )` |
| Method | IsFlexPipeTypeId | — | `public static bool IsFlexPipeTypeId ( Document document , ElementId pipeTypeId )` |
| Method | IsPipingSystemTypeId | — | `public static bool IsPipingSystemTypeId ( Document document , ElementId systemTypeId )` |
| Property | EndTangent | — | `public XYZ EndTangent { get ; set ; }` |
| Property | FlexPipeType | — | `public FlexPipeType FlexPipeType { get ; set ; }` |
| Property | FlowState | — | `public PipeFlowState FlowState { get ; }` |
| Property | Points | — | `public IList < XYZ > Points { get ; set ; }` |
| Property | StartTangent | — | `public XYZ StartTangent { get ; set ; }` |