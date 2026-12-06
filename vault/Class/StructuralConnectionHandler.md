---
type: StructuralConnectionHandler
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 21
tags: [revit-api, class]
---

# StructuralConnectionHandler

`Autodesk.Revit.DB.Structure.StructuralConnectionHandler` · Revit 2026 · 21 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddElementIds | — | `public void AddElementIds ( IList < ElementId > elemIds )` |
| Method | AddReferences | — | `public void AddReferences ( Document document , IList < Reference > picks )` |
| Method | Create | — | `` |
| Method | Create(Document, IList<ElementId>, ElementId) | — | `public static StructuralConnectionHandler Create ( Document document , IList < ElementId > idsToConnect , ElementId typeId )` |
| Method | Create(Document, IList<ElementId>, ElementId, IList<ConnectionInputPoint>) | — | `public static StructuralConnectionHandler Create ( Document document , IList < ElementId > idsToConnect , ElementId typeId , IList < ConnectionInputPoint > additionalInputPoints )` |
| Method | Create(Document, IList<ElementId>, String) | — | `public static StructuralConnectionHandler Create ( Document document , IList < ElementId > elementIds , string typeName )` |
| Method | CreateGenericConnection | — | `public static StructuralConnectionHandler CreateGenericConnection ( Document document , IList < ElementId > idsToConnect )` |
| Method | GetConnectedElementIds | — | `public IList < ElementId > GetConnectedElementIds ()` |
| Method | GetInputPoint | — | `public ConnectionInputPoint GetInputPoint ( Guid id )` |
| Method | GetInputPoints | — | `public IList < ConnectionInputPoint > GetInputPoints ()` |
| Method | GetInputReferences | — | `public IList < Reference > GetInputReferences ()` |
| Method | GetOrigin | — | `public XYZ GetOrigin ()` |
| Method | IsCustom | — | `public bool IsCustom ()` |
| Method | IsDetailed | — | `public bool IsDetailed ()` |
| Method | RemoveElementIds | — | `public void RemoveElementIds ( IList < ElementId > elemIds )` |
| Method | RemoveReferences | — | `public void RemoveReferences ( IList < Reference > picks )` |
| Method | SetDefaultElementOrder | — | `public void SetDefaultElementOrder ()` |
| Property | ApprovalTypeId | — | `public ElementId ApprovalTypeId { get ; set ; }` |
| Property | CodeCheckingStatus | — | `public StructuralConnectionCodeCheckingStatus CodeCheckingStatus { get ; set ; }` |
| Property | OverrideTypeParams | — | `public bool OverrideTypeParams { get ; set ; }` |
| Property | SingleElementEndIndex | — | `public int SingleElementEndIndex { get ; set ; }` |