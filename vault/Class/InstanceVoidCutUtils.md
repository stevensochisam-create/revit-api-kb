---
type: InstanceVoidCutUtils
namespace: Autodesk.Revit.DB
version: 2026
members: 7
tags: [revit-api, class]
---

# InstanceVoidCutUtils

`Autodesk.Revit.DB.InstanceVoidCutUtils` · Revit 2026 · 7 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddInstanceVoidCut | — | `public static void AddInstanceVoidCut ( Document document , Element element , Element cuttingInstance )` |
| Method | CanBeCutWithVoid | — | `public static bool CanBeCutWithVoid ( Element element )` |
| Method | GetCuttingVoidInstances | — | `public static ICollection < ElementId > GetCuttingVoidInstances ( Element element )` |
| Method | GetElementsBeingCut | — | `public static ICollection < ElementId > GetElementsBeingCut ( Element cuttingInstance )` |
| Method | InstanceVoidCutExists | — | `public static bool InstanceVoidCutExists ( Element element , Element cuttingInstance )` |
| Method | IsVoidInstanceCuttingElement | — | `public static bool IsVoidInstanceCuttingElement ( Element element )` |
| Method | RemoveInstanceVoidCut | — | `public static void RemoveInstanceVoidCut ( Document document , Element element , Element cuttingInstance )` |