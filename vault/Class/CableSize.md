---
type: CableSize
namespace: Autodesk.Revit.DB.Electrical
version: 2026
members: 18
tags: [revit-api, class]
---

# CableSize

`Autodesk.Revit.DB.Electrical.CableSize` · Revit 2026 · 18 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `public static CableSize Create ( Document document )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | Duplicate | — | `public CableSize Duplicate ()` |
| Method | GetCableSize | — | `public static CableSize GetCableSize ( Document document , ElementId cableSizeId )` |
| Method | GetCableSizeIdByName | — | `public static ElementId GetCableSizeIdByName ( Document document , string name )` |
| Method | GetCableSizeIds | — | `public static IList < ElementId > GetCableSizeIds ( Document document )` |
| Property | Comments | — | `public string Comments { get ; set ; }` |
| Property | GroundConductorSize | — | `public ElementId GroundConductorSize { get ; set ; }` |
| Property | HotConductorSize | — | `public ElementId HotConductorSize { get ; set ; }` |
| Property | Id | — | `public ElementId Id { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | Name | — | `public string Name { get ; set ; }` |
| Property | NeutralConductorSize | — | `public ElementId NeutralConductorSize { get ; set ; }` |
| Property | NumberOfGroundConductors | — | `public int NumberOfGroundConductors { get ; set ; }` |
| Property | NumberOfHotConductors | — | `public int NumberOfHotConductors { get ; set ; }` |
| Property | NumberOfNeutralConductors | — | `public int NumberOfNeutralConductors { get ; set ; }` |
| Property | NumberOfOtherConductors | — | `public int NumberOfOtherConductors { get ; set ; }` |
| Property | OtherConductorSize | — | `public ElementId OtherConductorSize { get ; set ; }` |