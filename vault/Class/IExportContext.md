---
type: IExportContext
namespace: Autodesk.Revit.DB
version: 2026
members: 17
tags: [revit-api, class]
---

# IExportContext

`Autodesk.Revit.DB.IExportContext` · Revit 2026 · 17 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Finish | — | `void Finish ()` |
| Method | IsCanceled | — | `bool IsCanceled ()` |
| Method | OnElementBegin | — | `RenderNodeAction OnElementBegin ( ElementId elementId )` |
| Method | OnElementEnd | — | `void OnElementEnd ( ElementId elementId )` |
| Method | OnFaceBegin | — | `RenderNodeAction OnFaceBegin ( FaceNode node )` |
| Method | OnFaceEnd | — | `void OnFaceEnd ( FaceNode node )` |
| Method | OnInstanceBegin | — | `RenderNodeAction OnInstanceBegin ( InstanceNode node )` |
| Method | OnInstanceEnd | — | `void OnInstanceEnd ( InstanceNode node )` |
| Method | OnLight | — | `void OnLight ( LightNode node )` |
| Method | OnLinkBegin | — | `RenderNodeAction OnLinkBegin ( LinkNode node )` |
| Method | OnLinkEnd | — | `void OnLinkEnd ( LinkNode node )` |
| Method | OnMaterial | — | `void OnMaterial ( MaterialNode node )` |
| Method | OnPolymesh | — | `void OnPolymesh ( PolymeshTopology node )` |
| Method | OnRPC | — | `void OnRPC ( RPCNode node )` |
| Method | OnViewBegin | — | `RenderNodeAction OnViewBegin ( ViewNode node )` |
| Method | OnViewEnd | — | `void OnViewEnd ( ElementId elementId )` |
| Method | Start | — | `bool Start ()` |