---
type: FailureDefinition
namespace: Autodesk.Revit.DB
version: 2026
members: 12
tags: [revit-api, class]
---

# FailureDefinition

`Autodesk.Revit.DB.FailureDefinition` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddResolutionType | — | `public FailureDefinition AddResolutionType ( FailureResolutionType type , string caption , Type classOfResolution )` |
| Method | CreateFailureDefinition | — | `public static FailureDefinition CreateFailureDefinition ( FailureDefinitionId id , FailureSeverity severity , string messageString )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetApplicableResolutionTypes | — | `public IList < FailureResolutionType > GetApplicableResolutionTypes ()` |
| Method | GetDefaultResolutionType | — | `public FailureResolutionType GetDefaultResolutionType ()` |
| Method | GetDescriptionText | — | `public string GetDescriptionText ()` |
| Method | GetResolutionCaption | — | `public string GetResolutionCaption ( FailureResolutionType type )` |
| Method | HasResolutions | — | `public bool HasResolutions ()` |
| Method | IsResolutionApplicable | — | `public bool IsResolutionApplicable ( FailureResolutionType type )` |
| Method | SetDefaultResolutionType | — | `public FailureDefinition SetDefaultResolutionType ( FailureResolutionType type )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | Severity | — | `public FailureSeverity Severity { get ; }` |