---
type: DirectShapeLibrary
namespace: Autodesk.Revit.DB
version: 2026
members: 12
tags: [revit-api, class]
---

# DirectShapeLibrary

`Autodesk.Revit.DB.DirectShapeLibrary` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddDefinition | — | `` |
| Method | AddDefinition(String, GeometryObject) | — | `public void AddDefinition ( string id , GeometryObject GNode )` |
| Method | AddDefinition(String, IList<GeometryObject>) | — | `public void AddDefinition ( string id , IList < GeometryObject > GNodes )` |
| Method | AddDefinitionType | — | `public void AddDefinitionType ( string id , ElementId typeId )` |
| Method | Contains | — | `public bool Contains ( string id )` |
| Method | ContainsType | — | `public bool ContainsType ( string name )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | FindDefinition | — | `public IList < GeometryObject > FindDefinition ( string id )` |
| Method | FindDefinitionType | — | `public ElementId FindDefinitionType ( string id )` |
| Method | GetDirectShapeLibrary | — | `public static DirectShapeLibrary GetDirectShapeLibrary ( Document ADoc )` |
| Method | Reset | — | `public void Reset ()` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |