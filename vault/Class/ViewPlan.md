---
type: ViewPlan
namespace: Autodesk.Revit.DB
version: 2026
members: 12
tags: [revit-api, class]
---

# ViewPlan

`Autodesk.Revit.DB.ViewPlan` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CheckPlanViewRangeValidity | — | `public IList < PlanViewRangeError > CheckPlanViewRangeValidity ( PlanViewRange planViewRange )` |
| Method | Create | — | `public static ViewPlan Create ( Document document , ElementId viewFamilyTypeId , ElementId levelId )` |
| Method | CreateAreaPlan | — | `public static ViewPlan CreateAreaPlan ( Document document , ElementId areaSchemeId , ElementId levelId )` |
| Method | GetUnderlayBaseLevel | — | `public ElementId GetUnderlayBaseLevel ()` |
| Method | GetUnderlayOrientation | — | `public UnderlayOrientation GetUnderlayOrientation ()` |
| Method | GetUnderlayTopLevel | — | `public ElementId GetUnderlayTopLevel ()` |
| Method | GetViewRange | — | `public PlanViewRange GetViewRange ()` |
| Method | SetUnderlayBaseLevel | — | `public void SetUnderlayBaseLevel ( ElementId levelId )` |
| Method | SetUnderlayOrientation | — | `public void SetUnderlayOrientation ( UnderlayOrientation uo )` |
| Method | SetUnderlayRange | — | `public void SetUnderlayRange ( ElementId baseLevelId , ElementId topLevelId )` |
| Method | SetViewRange | — | `public void SetViewRange ( PlanViewRange planViewRange )` |
| Property | AreaScheme | — | `public AreaScheme AreaScheme { get ; }` |