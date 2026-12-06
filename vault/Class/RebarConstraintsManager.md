---
type: RebarConstraintsManager
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 18
tags: [revit-api, class]
---

# RebarConstraintsManager

`Autodesk.Revit.DB.Structure.RebarConstraintsManager` · Revit 2026 · 18 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AllowConstraintTargets | — | `public bool AllowConstraintTargets ( RebarConstrainedHandle handle , IList < Reference > targetsToConstrain )` |
| Method | ApplyRebarConstraints | — | `public bool ApplyRebarConstraints ( IList < RebarConstraint > constraintsToApply , IList < Reference > oldTargets , IList < Reference > newTargets )` |
| Method | ClearHandleConstraintPairHighlighting | — | `public void ClearHandleConstraintPairHighlighting ( Document aDoc )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetAllConstrainedHandles | — | `public IList < RebarConstrainedHandle > GetAllConstrainedHandles ()` |
| Method | GetAllHandles | — | `public IList < RebarConstrainedHandle > GetAllHandles ()` |
| Method | GetConstraintCandidatesForHandle | — | `` |
| Method | GetConstraintCandidatesForHandle(RebarConstrainedHandle, ElementId) | — | `public IList < RebarConstraint > GetConstraintCandidatesForHandle ( RebarConstrainedHandle handle , ElementId elementId )` |
| Method | GetConstraintCandidatesForHandle(RebarConstrainedHandle, Reference) | — | `public IList < RebarConstraint > GetConstraintCandidatesForHandle ( RebarConstrainedHandle handle , Reference reference )` |
| Method | GetCurrentConstraintOnHandle | — | `public RebarConstraint GetCurrentConstraintOnHandle ( RebarConstrainedHandle handle )` |
| Method | GetPreferredConstraintOnHandle | — | `public RebarConstraint GetPreferredConstraintOnHandle ( RebarConstrainedHandle handle )` |
| Method | HasValidRebar | — | `public bool HasValidRebar ()` |
| Method | HighlightHandleConstraintPairInAllViews | — | `public void HighlightHandleConstraintPairInAllViews ( Document aDoc , RebarConstrainedHandle handle , RebarConstraint constraint )` |
| Method | RemovePreferredConstraintFromHandle | — | `public void RemovePreferredConstraintFromHandle ( RebarConstrainedHandle handle )` |
| Method | SetPreferredConstraint | — | `public void SetPreferredConstraint ( RebarConstraint constraint )` |
| Method | SetPreferredConstraintsToSurfaceForHandles | — | `public void SetPreferredConstraintsToSurfaceForHandles ( IList < RebarConstrainedHandle > handles )` |
| Property | IsRebarConstrainedPlacementEnabled | — | `public static bool IsRebarConstrainedPlacementEnabled { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |