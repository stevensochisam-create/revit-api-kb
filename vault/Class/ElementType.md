---
type: ElementType
namespace: Autodesk.Revit.DB
version: 2026
members: 10
tags: [revit-api, class]
---

# ElementType

`Autodesk.Revit.DB.ElementType` · Revit 2026 · 10 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Duplicate | — | `public ElementType Duplicate ( string name )` |
| Method | GetPreviewImage | — | `public virtual Bitmap GetPreviewImage ( Size size )` |
| Method | GetSimilarTypes | — | `public ICollection < ElementId > GetSimilarTypes ()` |
| Method | IsSimilarType | — | `public bool IsSimilarType ( ElementId typeId )` |
| Method | IsValidDefaultFamilyType | — | `public bool IsValidDefaultFamilyType ( ElementId familyCategoryId )` |
| Property | CanBeCopied | — | `public bool CanBeCopied { get ; }` |
| Property | CanBeDeleted | — | `public bool CanBeDeleted { get ; }` |
| Property | CanBeRenamed | — | `public bool CanBeRenamed { get ; }` |
| Property | FamilyName | — | `public string FamilyName { get ; }` |
| Property | Name | — | `public override string Name { set ; }` |