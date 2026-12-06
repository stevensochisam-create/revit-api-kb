---
type: ElementPhaseStatusFilter
namespace: Autodesk.Revit.DB
version: 2026
members: 7
tags: [revit-api, class]
---

# ElementPhaseStatusFilter

`Autodesk.Revit.DB.ElementPhaseStatusFilter` · Revit 2026 · 7 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | ElementPhaseStatusFilter | — | `` |
| Constructor | ElementPhaseStatusFilter(ElementId, ElementOnPhaseStatus) | — | `public ElementPhaseStatusFilter ( ElementId phaseId , ElementOnPhaseStatus phaseStatus )` |
| Constructor | ElementPhaseStatusFilter(ElementId, ElementOnPhaseStatus, Boolean) | — | `public ElementPhaseStatusFilter ( ElementId phaseId , ElementOnPhaseStatus phaseStatus , bool inverted )` |
| Constructor | ElementPhaseStatusFilter(ElementId, ICollection<ElementOnPhaseStatus>) | — | `public ElementPhaseStatusFilter ( ElementId phaseId , ICollection < ElementOnPhaseStatus > phaseStatuses )` |
| Constructor | ElementPhaseStatusFilter(ElementId, ICollection<ElementOnPhaseStatus>, Boolean) | — | `public ElementPhaseStatusFilter ( ElementId phaseId , ICollection < ElementOnPhaseStatus > phaseStatuses , bool inverted )` |
| Method | GetPhaseStatuses | — | `public ICollection < ElementOnPhaseStatus > GetPhaseStatuses ()` |
| Property | PhaseId | — | `public ElementId PhaseId { get ; }` |