---
type: RoutingPreferenceRule
namespace: Autodesk.Revit.DB
version: 2026
members: 10
tags: [revit-api, class]
---

# RoutingPreferenceRule

`Autodesk.Revit.DB.RoutingPreferenceRule` · Revit 2026 · 10 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | RoutingPreferenceRule | — | `public RoutingPreferenceRule ( ElementId MEPPartId , string description )` |
| Method | AddCriterion | — | `public void AddCriterion ( RoutingCriterionBase myCriterion )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetCriterion | — | `public RoutingCriterionBase GetCriterion ( int index )` |
| Method | RemoveCriteron | — | `public void RemoveCriteron ( int index )` |
| Property | Description | — | `public string Description { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | MEPPartId | — | `public ElementId MEPPartId { get ; }` |
| Property | NumberOfCriteria | — | `public int NumberOfCriteria { get ; }` |
| Property | RoutingPreferenceManager | — | `public RoutingPreferenceManager RoutingPreferenceManager { get ; }` |