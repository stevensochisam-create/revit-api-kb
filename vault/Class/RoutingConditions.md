---
type: RoutingConditions
namespace: Autodesk.Revit.DB
version: 2026
members: 9
tags: [revit-api, class]
---

# RoutingConditions

`Autodesk.Revit.DB.RoutingConditions` · Revit 2026 · 9 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | RoutingConditions | — | `public RoutingConditions ( RoutingPreferenceErrorLevel errorLevel )` |
| Method | AppendCondition | — | `public void AppendCondition ( RoutingCondition condition )` |
| Method | Clear | — | `public void Clear ()` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetConditionAt | — | `public RoutingCondition GetConditionAt ( int index )` |
| Method | GetNumberOfConditions | — | `public int GetNumberOfConditions ()` |
| Property | ErrorLevel | — | `public RoutingPreferenceErrorLevel ErrorLevel { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | PreferredJunctionType | — | `public PreferredJunctionType PreferredJunctionType { get ; set ; }` |