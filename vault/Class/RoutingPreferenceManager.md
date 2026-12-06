---
type: RoutingPreferenceManager
namespace: Autodesk.Revit.DB
version: 2026
members: 12
tags: [revit-api, class]
---

# RoutingPreferenceManager

`Autodesk.Revit.DB.RoutingPreferenceManager` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddRule | — | `` |
| Method | AddRule(RoutingPreferenceRuleGroupType, RoutingPreferenceRule) | — | `public void AddRule ( RoutingPreferenceRuleGroupType groupType , RoutingPreferenceRule rule )` |
| Method | AddRule(RoutingPreferenceRuleGroupType, RoutingPreferenceRule, Int32) | — | `public void AddRule ( RoutingPreferenceRuleGroupType groupType , RoutingPreferenceRule rule , int index )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetMEPPartId | — | `public ElementId GetMEPPartId ( RoutingPreferenceRuleGroupType groupType , RoutingConditions conditions )` |
| Method | GetNumberOfRules | — | `public int GetNumberOfRules ( RoutingPreferenceRuleGroupType eGroupType )` |
| Method | GetRule | — | `public RoutingPreferenceRule GetRule ( RoutingPreferenceRuleGroupType groupType , int index )` |
| Method | GetSharedSizes | — | `public IList < ElementId > GetSharedSizes ( double size , ConnectorProfileType shape )` |
| Method | RemoveRule | — | `public void RemoveRule ( RoutingPreferenceRuleGroupType groupType , int index )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | OwnerId | — | `public ElementId OwnerId { get ; }` |
| Property | PreferredJunctionType | — | `public PreferredJunctionType PreferredJunctionType { get ; set ; }` |