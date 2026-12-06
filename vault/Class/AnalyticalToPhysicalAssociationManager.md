---
type: AnalyticalToPhysicalAssociationManager
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 11
tags: [revit-api, class]
---

# AnalyticalToPhysicalAssociationManager

`Autodesk.Revit.DB.Structure.AnalyticalToPhysicalAssociationManager` · Revit 2026 · 11 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddAssociation | — | `` |
| Method | AddAssociation(ElementId, ElementId) | — | `public void AddAssociation ( ElementId analyticalElementId , ElementId physicalElementId )` |
| Method | AddAssociation(ISet<ElementId>, ISet<ElementId>) | — | `public void AddAssociation ( ISet < ElementId > analyticalElementIds , ISet < ElementId > physicalElementIds )` |
| Method | GetAnalyticalToPhysicalAssociationManager | — | `public static AnalyticalToPhysicalAssociationManager GetAnalyticalToPhysicalAssociationManager ( Document doc )` |
| Method | GetAssociatedElementId | — | `public ElementId GetAssociatedElementId ( ElementId elementId )` |
| Method | GetAssociatedElementIds | — | `public ISet < ElementId > GetAssociatedElementIds ( ElementId elementId )` |
| Method | HasAssociation | — | `public bool HasAssociation ( ElementId id )` |
| Method | IsAnalyticalElement | — | `public static bool IsAnalyticalElement ( Document doc , ElementId id )` |
| Method | IsPhysicalElement | — | `public static bool IsPhysicalElement ( Document doc , ElementId id )` |
| Method | RemoveAssociation | — | `public void RemoveAssociation ( ElementId id )` |
| Property | EnableAssistedAssociation | — | `public static bool EnableAssistedAssociation { get ; set ; }` |