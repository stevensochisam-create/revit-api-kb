---
type: RevitLinkGraphicsSettings
namespace: Autodesk.Revit.DB
version: 2026
members: 23
tags: [revit-api, class]
---

# RevitLinkGraphicsSettings

`Autodesk.Revit.DB.RevitLinkGraphicsSettings` · Revit 2026 · 23 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | RevitLinkGraphicsSettings | — | `public RevitLinkGraphicsSettings ()` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetDiscipline | — | `public ViewDiscipline GetDiscipline ()` |
| Method | GetDisciplineType | — | `public LinkVisibility GetDisciplineType ()` |
| Method | GetPhaseFilterId | — | `public ElementId GetPhaseFilterId ()` |
| Method | GetPhaseFilterType | — | `public LinkVisibility GetPhaseFilterType ()` |
| Method | GetPhaseId | — | `public ElementId GetPhaseId ()` |
| Method | GetPhaseType | — | `public LinkVisibility GetPhaseType ()` |
| Method | GetViewDetailLevel | — | `public ViewDetailLevel GetViewDetailLevel ()` |
| Method | GetViewDetailLevelType | — | `public LinkVisibility GetViewDetailLevelType ()` |
| Method | IsViewRangeSupported | — | `public static bool IsViewRangeSupported ( View view )` |
| Method | SetDiscipline | — | `public void SetDiscipline ( LinkVisibility disciplineType , ViewDiscipline discipline )` |
| Method | SetPhase | — | `public void SetPhase ( LinkVisibility phaseType , ElementId phaseId )` |
| Method | SetPhaseFilter | — | `public void SetPhaseFilter ( LinkVisibility phaseFilterType , ElementId phaseFilterId )` |
| Method | SetViewDetailLevel | — | `public void SetViewDetailLevel ( LinkVisibility viewDetailLevelType , ViewDetailLevel viewDetailLevel )` |
| Property | ColorFill | — | `public LinkVisibility ColorFill { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | LinkVisibilityType | — | `public LinkVisibility LinkVisibilityType { get ; set ; }` |
| Property | LinkedViewId | — | `public ElementId LinkedViewId { get ; set ; }` |
| Property | NestedLinks | — | `public LinkVisibility NestedLinks { get ; set ; }` |
| Property | ObjectStyles | — | `public LinkVisibility ObjectStyles { get ; set ; }` |
| Property | ViewFilterType | — | `public LinkVisibility ViewFilterType { get ; set ; }` |
| Property | ViewRange | — | `public LinkVisibility ViewRange { get ; set ; }` |