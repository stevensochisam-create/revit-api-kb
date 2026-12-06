---
type: BindingMap
namespace: Autodesk.Revit.DB
version: 2026
members: 11
tags: [revit-api, class]
---

# BindingMap

`Autodesk.Revit.DB.BindingMap` · Revit 2026 · 11 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Clear | — | `public override void Clear ()` |
| Method | Contains | — | `public override bool Contains ( Definition key )` |
| Method | Erase | — | `public override int Erase ( Definition key )` |
| Method | Insert | — | `` |
| Method | Insert(Definition, Binding) | — | `public override bool Insert ( Definition key , Binding item )` |
| Method | Insert(Definition, Binding, ForgeTypeId) | — | `public virtual bool Insert ( Definition key , Binding item , ForgeTypeId groupTypeId )` |
| Method | ReInsert | — | `` |
| Method | ReInsert(Definition, Binding) | — | `public virtual bool ReInsert ( Definition key , Binding item )` |
| Method | ReInsert(Definition, Binding, ForgeTypeId) | — | `public virtual bool ReInsert ( Definition key , Binding item , ForgeTypeId groupTypeId )` |
| Method | Remove | — | `public virtual bool Remove ( Definition key )` |
| Property | Item | — | `public override Binding this [ Definition key ] { get ; set ; }` |