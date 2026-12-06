---
type: MultiReferenceAnnotationType
namespace: Autodesk.Revit.DB
version: 2026
members: 11
tags: [revit-api, class]
---

# MultiReferenceAnnotationType

`Autodesk.Revit.DB.MultiReferenceAnnotationType` · Revit 2026 · 11 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CreateDefault | — | `public static MultiReferenceAnnotationType CreateDefault ( Document document )` |
| Method | GetAllowedTagCategory | — | `public ElementId GetAllowedTagCategory ()` |
| Method | IsAllowedDimensionStyle | — | `public bool IsAllowedDimensionStyle ( ElementId dimensionStyleId )` |
| Method | IsAllowedReferenceCategory | — | `public bool IsAllowedReferenceCategory ( ElementId referenceCategoryId )` |
| Method | IsAllowedTagCategory | — | `public static bool IsAllowedTagCategory ( ElementId tagCategoryId )` |
| Method | IsAllowedTagType | — | `public bool IsAllowedTagType ( ElementId tagTypeId )` |
| Property | DimensionStyleId | — | `public ElementId DimensionStyleId { get ; set ; }` |
| Property | GroupTagHeads | — | `public bool GroupTagHeads { get ; set ; }` |
| Property | ReferenceCategoryId | — | `public ElementId ReferenceCategoryId { get ; }` |
| Property | ShowDimensionText | — | `public bool ShowDimensionText { get ; set ; }` |
| Property | TagTypeId | — | `public ElementId TagTypeId { get ; set ; }` |