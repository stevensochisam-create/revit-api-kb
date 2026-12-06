---
type: NumberSystem
namespace: Autodesk.Revit.DB
version: 2026
members: 12
tags: [revit-api, class]
---

# NumberSystem

`Autodesk.Revit.DB.NumberSystem` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(Document, ElementId, LinkElementId, Reference) | — | `public static NumberSystem Create ( Document document , ElementId viewId , LinkElementId numberedElementId , Reference referenceCurve )` |
| Method | Create(Document, ElementId, LinkElementId, StairsNumberSystemReferenceOption, LinkElementId) | — | `public static NumberSystem Create ( Document document , ElementId viewId , LinkElementId hostElementId , StairsNumberSystemReferenceOption referenceOption , LinkElementId placementLevelId )` |
| Method | GetReferencePick | — | `public Reference GetReferencePick ()` |
| Method | SetReferencePick | — | `public void SetReferencePick ( Reference referencePick )` |
| Property | JustifyOffset | — | `public double JustifyOffset { get ; set ; }` |
| Property | JustifyOption | — | `public NumberSystemJustifyOption JustifyOption { get ; set ; }` |
| Property | NumberDisplayRule | — | `public NumberSystemDisplayRule NumberDisplayRule { get ; set ; }` |
| Property | NumberOrientation | — | `public TagOrientation NumberOrientation { get ; set ; }` |
| Property | NumberedElementId | — | `public LinkElementId NumberedElementId { get ; }` |
| Property | PlacementLevelId | — | `public LinkElementId PlacementLevelId { get ; }` |
| Property | ReferenceOffset | — | `public double ReferenceOffset { get ; set ; }` |