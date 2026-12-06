---
type: ElementId
namespace: Autodesk.Revit.DB
version: 2026
members: 13
tags: [revit-api, class]
---

# ElementId

`Autodesk.Revit.DB.ElementId` · Revit 2026 · 13 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | ElementId | — | `` |
| Constructor | ElementId(BuiltInCategory) | — | `public ElementId ( BuiltInCategory categoryId )` |
| Constructor | ElementId(BuiltInParameter) | — | `public ElementId ( BuiltInParameter parameterId )` |
| Constructor | ElementId(Int64) | — | `public ElementId ( long id )` |
| Method | Compare | — | `public int Compare ( ElementId id )` |
| Method | CompareTo | — | `public virtual int CompareTo ( Object id )` |
| Method | Equals | — | `public override bool Equals ( Object obj )` |
| Method | GetHashCode | — | `public override int GetHashCode ()` |
| Method | Parse | — | `public static ElementId Parse ( string idStr )` |
| Method | ToString | — | `public override string ToString ()` |
| Method | TryParse | — | `public static bool TryParse ( string idStr , out ElementId id )` |
| Property | InvalidElementId | — | `public static ElementId InvalidElementId { get ; }` |
| Property | Value | — | `public long Value { get ; }` |