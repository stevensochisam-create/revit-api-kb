---
type: FailureMessageAccessor
namespace: Autodesk.Revit.DB
version: 2026
members: 15
tags: [revit-api, class]
---

# FailureMessageAccessor

`Autodesk.Revit.DB.FailureMessageAccessor` · Revit 2026 · 15 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CloneFailureMessage | — | `public FailureMessage CloneFailureMessage ()` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetAdditionalElementIds | — | `public ICollection < ElementId > GetAdditionalElementIds ()` |
| Method | GetCurrentResolutionType | — | `public FailureResolutionType GetCurrentResolutionType ()` |
| Method | GetDefaultResolutionCaption | — | `public string GetDefaultResolutionCaption ()` |
| Method | GetDescriptionText | — | `public string GetDescriptionText ()` |
| Method | GetFailingElementIds | — | `public ICollection < ElementId > GetFailingElementIds ()` |
| Method | GetFailureDefinitionId | — | `public FailureDefinitionId GetFailureDefinitionId ()` |
| Method | GetNumberOfResolutions | — | `public int GetNumberOfResolutions ()` |
| Method | GetSeverity | — | `public FailureSeverity GetSeverity ()` |
| Method | HasResolutionOfType | — | `public bool HasResolutionOfType ( FailureResolutionType type )` |
| Method | HasResolutions | — | `public bool HasResolutions ()` |
| Method | SetCurrentResolutionType | — | `public void SetCurrentResolutionType ( FailureResolutionType resolutionType )` |
| Method | ShouldMergeWithMessage | — | `public bool ShouldMergeWithMessage ( FailureMessageAccessor messageToMergeWith )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |