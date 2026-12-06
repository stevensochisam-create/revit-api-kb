---
type: Categories
namespace: Autodesk.Revit.DB
version: 2026
members: 11
tags: [revit-api, class]
---

# Categories

`Autodesk.Revit.DB.Categories` · Revit 2026 · 11 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Contains | — | `public override bool Contains ( string name )` |
| Method | ForwardIterator | — | `public override CategoryNameMapIterator ForwardIterator ()` |
| Method | GetEnumerator | — | `public override IEnumerator GetEnumerator ()` |
| Method | Insert | — | `public override bool Insert ( string key , Category item )` |
| Method | NewSubcategory | — | `public Category NewSubcategory ( Category parentCategory , string name )` |
| Method | ReverseIterator | — | `public override CategoryNameMapIterator ReverseIterator ()` |
| Property | IsEmpty | — | `public override bool IsEmpty { get ; }` |
| Property | Item | — | `` |
| Property | Item(BuiltInCategory) | — | `public virtual Category this [ BuiltInCategory categoryId ] { get ; }` |
| Property | Item(String) | — | `public override Category this [ string name ] { get ; set ; }` |
| Property | Size | — | `public override int Size { get ; }` |