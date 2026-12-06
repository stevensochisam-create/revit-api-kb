---
type: DocumentChangedEventArgs
namespace: Autodesk.Revit.DB.Events
version: 2026
members: 10
tags: [revit-api, class]
---

# DocumentChangedEventArgs

`Autodesk.Revit.DB.Events.DocumentChangedEventArgs` · Revit 2026 · 10 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | GetAddedElementIds | — | `` |
| Method | GetAddedElementIds | — | `public ICollection < ElementId > GetAddedElementIds ()` |
| Method | GetAddedElementIds(ElementFilter) | — | `public ICollection < ElementId > GetAddedElementIds ( ElementFilter filter )` |
| Method | GetDeletedElementIds | — | `public ICollection < ElementId > GetDeletedElementIds ()` |
| Method | GetDocument | — | `public Document GetDocument ()` |
| Method | GetModifiedElementIds | — | `` |
| Method | GetModifiedElementIds | — | `public ICollection < ElementId > GetModifiedElementIds ()` |
| Method | GetModifiedElementIds(ElementFilter) | — | `public ICollection < ElementId > GetModifiedElementIds ( ElementFilter filter )` |
| Method | GetTransactionNames | — | `public IList < string > GetTransactionNames ()` |
| Property | Operation | — | `public UndoOperation Operation { get ; }` |