---
type: LoadCase
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 9
tags: [revit-api, class]
---

# LoadCase

`Autodesk.Revit.DB.Structure.LoadCase` · Revit 2026 · 9 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(Document, String, ElementId, ElementId) | — | `public static LoadCase Create ( Document document , string name , ElementId natureId , ElementId subcategoryId )` |
| Method | Create(Document, String, ElementId, LoadCaseCategory) | — | `public static LoadCase Create ( Document document , string name , ElementId natureId , LoadCaseCategory loadCaseCategory )` |
| Method | IsLoadCaseSubcategoryId | — | `public bool IsLoadCaseSubcategoryId ( ElementId loadCaseSubcategoryId )` |
| Method | IsLoadNatureId | — | `public bool IsLoadNatureId ( ElementId natureId )` |
| Method | IsNumberUnique | — | `public static bool IsNumberUnique ( Document document , int number )` |
| Property | NatureId | — | `public ElementId NatureId { get ; set ; }` |
| Property | Number | — | `public int Number { get ; set ; }` |
| Property | SubcategoryId | — | `public ElementId SubcategoryId { get ; set ; }` |