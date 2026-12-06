---
type: LoadCombination
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 11
tags: [revit-api, class]
---

# LoadCombination

`Autodesk.Revit.DB.Structure.LoadCombination` · Revit 2026 · 11 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(Document, String) | — | `public static LoadCombination Create ( Document document , string name )` |
| Method | Create(Document, String, LoadCombinationType, LoadCombinationState) | — | `public static LoadCombination Create ( Document document , string name , LoadCombinationType type , LoadCombinationState state )` |
| Method | GetCaseAndCombinationIds | — | `public IList < ElementId > GetCaseAndCombinationIds ()` |
| Method | GetComponents | — | `public IList < LoadComponent > GetComponents ()` |
| Method | GetUsageIds | — | `public IList < ElementId > GetUsageIds ()` |
| Method | SetComponents | — | `public void SetComponents ( IList < LoadComponent > components )` |
| Method | SetUsageIds | — | `public void SetUsageIds ( IList < ElementId > usageIds )` |
| Property | IsThirdPartyGenerated | — | `public bool IsThirdPartyGenerated { get ; }` |
| Property | State | — | `public LoadCombinationState State { get ; set ; }` |
| Property | Type | — | `public LoadCombinationType Type { get ; set ; }` |