---
type: RevitLinkInstance
namespace: Autodesk.Revit.DB
version: 2026
members: 6
tags: [revit-api, class]
---

# RevitLinkInstance

`Autodesk.Revit.DB.RevitLinkInstance` · Revit 2026 · 6 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(Document, ElementId) | — | `public static RevitLinkInstance Create ( Document document , ElementId revitLinkTypeId )` |
| Method | Create(Document, ElementId, ImportPlacement) | — | `public static RevitLinkInstance Create ( Document document , ElementId revitLinkTypeId , ImportPlacement placement )` |
| Method | GetLinkDocument | — | `public Document GetLinkDocument ()` |
| Method | MoveBasePointToHostBasePoint | — | `public void MoveBasePointToHostBasePoint ( bool resetToOriginalRotation )` |
| Method | MoveOriginToHostOrigin | — | `public void MoveOriginToHostOrigin ( bool resetToOriginalRotation )` |