---
type: FailureMessage
namespace: Autodesk.Revit.DB
version: 2026
members: 16
tags: [revit-api, class]
---

# FailureMessage

`Autodesk.Revit.DB.FailureMessage` · Revit 2026 · 16 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | FailureMessage | — | `public FailureMessage ( FailureDefinitionId id )` |
| Method | AddResolution | — | `public FailureMessage AddResolution ( FailureResolutionType type , FailureResolution resolution )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetAdditionalElements | — | `public ICollection < ElementId > GetAdditionalElements ()` |
| Method | GetDefaultResolutionCaption | — | `public string GetDefaultResolutionCaption ()` |
| Method | GetDescriptionText | — | `public string GetDescriptionText ()` |
| Method | GetFailingElements | — | `public ICollection < ElementId > GetFailingElements ()` |
| Method | GetFailureDefinitionId | — | `public FailureDefinitionId GetFailureDefinitionId ()` |
| Method | GetSeverity | — | `public FailureSeverity GetSeverity ()` |
| Method | HasResolutionOfType | — | `public bool HasResolutionOfType ( FailureResolutionType type )` |
| Method | HasResolutions | — | `public bool HasResolutions ()` |
| Method | SetAdditionalElement | — | `public FailureMessage SetAdditionalElement ( ElementId additionalElement )` |
| Method | SetAdditionalElements | — | `public FailureMessage SetAdditionalElements ( ICollection < ElementId > additionalElements )` |
| Method | SetFailingElement | — | `public FailureMessage SetFailingElement ( ElementId id )` |
| Method | SetFailingElements | — | `public FailureMessage SetFailingElements ( ICollection < ElementId > idsToShow )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |