---
type: ElectricalDemandFactorDefinition
namespace: Autodesk.Revit.DB.Electrical
version: 2026
members: 12
tags: [revit-api, class]
---

# ElectricalDemandFactorDefinition

`Autodesk.Revit.DB.Electrical.ElectricalDemandFactorDefinition` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | ElectricalDemandFactorDefinition | — | `public ElectricalDemandFactorDefinition ()` |
| Method | AddValue | — | `public void AddValue ( ElectricalDemandFactorValue dfValue )` |
| Method | ClearValues | — | `public void ClearValues ()` |
| Method | Create | — | `public static ElectricalDemandFactorDefinition Create ( Document ADoc , string strName )` |
| Method | GetApplicableDemandFactor | — | `public double GetApplicableDemandFactor ( double numberOrLoad )` |
| Method | GetValues | — | `public ICollection < ElectricalDemandFactorValue > GetValues ()` |
| Method | GetValuesCount | — | `public int GetValuesCount ()` |
| Method | RemoveValue | — | `public void RemoveValue ( ElectricalDemandFactorValue dfValue )` |
| Method | SetValues | — | `public void SetValues ( ICollection < ElectricalDemandFactorValue > values )` |
| Property | AdditionalLoad | — | `public double AdditionalLoad { get ; set ; }` |
| Property | IncludeAdditionalLoad | — | `public bool IncludeAdditionalLoad { get ; set ; }` |
| Property | RuleType | — | `public ElectricalDemandFactorRule RuleType { get ; set ; }` |