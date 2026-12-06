---
type: PerformanceAdviser
namespace: Autodesk.Revit.DB
version: 2026
members: 31
tags: [revit-api, class]
---

# PerformanceAdviser

`Autodesk.Revit.DB.PerformanceAdviser` · Revit 2026 · 31 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddRule | — | `public void AddRule ( PerformanceAdviserRuleId id , IPerformanceAdviserRule rule )` |
| Method | DeleteRule | — | `public void DeleteRule ( PerformanceAdviserRuleId id )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | ExecuteAllRules | — | `public IList < FailureMessage > ExecuteAllRules ( Document document )` |
| Method | ExecuteRules | — | `` |
| Method | ExecuteRules(Document, IList<Int32>) | — | `public IList < FailureMessage > ExecuteRules ( Document document , IList < int > rules )` |
| Method | ExecuteRules(Document, IList<PerformanceAdviserRuleId>) | — | `public IList < FailureMessage > ExecuteRules ( Document document , IList < PerformanceAdviserRuleId > rules )` |
| Method | GetAllRuleIds | — | `public IList < PerformanceAdviserRuleId > GetAllRuleIds ()` |
| Method | GetElementFilterFromRule | — | `` |
| Method | GetElementFilterFromRule(Int32, Document) | — | `public ElementFilter GetElementFilterFromRule ( int index , Document document )` |
| Method | GetElementFilterFromRule(PerformanceAdviserRuleId, Document) | — | `public ElementFilter GetElementFilterFromRule ( PerformanceAdviserRuleId id , Document document )` |
| Method | GetNumberOfRules | — | `public int GetNumberOfRules ()` |
| Method | GetPerformanceAdviser | — | `public static PerformanceAdviser GetPerformanceAdviser ()` |
| Method | GetRuleDescription | — | `` |
| Method | GetRuleDescription(Int32) | — | `public string GetRuleDescription ( int index )` |
| Method | GetRuleDescription(PerformanceAdviserRuleId) | — | `public string GetRuleDescription ( PerformanceAdviserRuleId id )` |
| Method | GetRuleId | — | `public PerformanceAdviserRuleId GetRuleId ( int index )` |
| Method | GetRuleName | — | `` |
| Method | GetRuleName(Int32) | — | `public string GetRuleName ( int index )` |
| Method | GetRuleName(PerformanceAdviserRuleId) | — | `public string GetRuleName ( PerformanceAdviserRuleId id )` |
| Method | IsRuleEnabled | — | `` |
| Method | IsRuleEnabled(Int32) | — | `public bool IsRuleEnabled ( int index )` |
| Method | IsRuleEnabled(PerformanceAdviserRuleId) | — | `public bool IsRuleEnabled ( PerformanceAdviserRuleId id )` |
| Method | PostWarning | — | `public void PostWarning ( FailureMessage message )` |
| Method | SetRuleEnabled | — | `` |
| Method | SetRuleEnabled(Int32, Boolean) | — | `public void SetRuleEnabled ( int index , bool enabled )` |
| Method | SetRuleEnabled(PerformanceAdviserRuleId, Boolean) | — | `public void SetRuleEnabled ( PerformanceAdviserRuleId id , bool enabled )` |
| Method | WillRuleCheckElements | — | `` |
| Method | WillRuleCheckElements(Int32) | — | `public bool WillRuleCheckElements ( int index )` |
| Method | WillRuleCheckElements(PerformanceAdviserRuleId) | — | `public bool WillRuleCheckElements ( PerformanceAdviserRuleId id )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |