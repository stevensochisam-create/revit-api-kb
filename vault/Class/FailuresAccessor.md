---
type: FailuresAccessor
namespace: Autodesk.Revit.DB
version: 2026
members: 35
tags: [revit-api, class]
---

# FailuresAccessor

`Autodesk.Revit.DB.FailuresAccessor` · Revit 2026 · 35 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanCommitPendingTransaction | — | `public bool CanCommitPendingTransaction ()` |
| Method | CanRollBackPendingTransaction | — | `public bool CanRollBackPendingTransaction ()` |
| Method | CommitPendingTransaction | — | `public TransactionStatus CommitPendingTransaction ()` |
| Method | DeleteAllWarnings | — | `public void DeleteAllWarnings ()` |
| Method | DeleteElements | — | `public void DeleteElements ( IList < ElementId > idsToDelete )` |
| Method | DeleteWarning | — | `public void DeleteWarning ( FailureMessageAccessor failure )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetAttemptedResolutionTypes | — | `public IList < FailureResolutionType > GetAttemptedResolutionTypes ( FailureMessageAccessor failure )` |
| Method | GetDocument | — | `public Document GetDocument ()` |
| Method | GetFailureHandlingOptions | — | `public FailureHandlingOptions GetFailureHandlingOptions ()` |
| Method | GetFailureMessages | — | `` |
| Method | GetFailureMessages | — | `public IList < FailureMessageAccessor > GetFailureMessages ()` |
| Method | GetFailureMessages(FailureSeverity) | — | `public IList < FailureMessageAccessor > GetFailureMessages ( FailureSeverity severity )` |
| Method | GetSeverity | — | `public FailureSeverity GetSeverity ()` |
| Method | GetTransactionName | — | `public string GetTransactionName ()` |
| Method | IsActive | — | `public bool IsActive ()` |
| Method | IsElementsDeletionPermitted | — | `` |
| Method | IsElementsDeletionPermitted | — | `public bool IsElementsDeletionPermitted ()` |
| Method | IsElementsDeletionPermitted(IList<ElementId>) | — | `public bool IsElementsDeletionPermitted ( IList < ElementId > idsToDelete )` |
| Method | IsElementsDeletionPermitted(IList<ElementId>, String) | — | `public bool IsElementsDeletionPermitted ( IList < ElementId > idsToDelete , out string reason )` |
| Method | IsFailureResolutionPermitted | — | `` |
| Method | IsFailureResolutionPermitted | — | `public bool IsFailureResolutionPermitted ()` |
| Method | IsFailureResolutionPermitted(FailureMessageAccessor) | — | `public bool IsFailureResolutionPermitted ( FailureMessageAccessor failure )` |
| Method | IsFailureResolutionPermitted(FailureMessageAccessor, FailureResolutionType) | — | `public bool IsFailureResolutionPermitted ( FailureMessageAccessor failure , FailureResolutionType resolutionType )` |
| Method | IsPending | — | `public bool IsPending ()` |
| Method | IsTransactionBeingCommitted | — | `public bool IsTransactionBeingCommitted ()` |
| Method | JournalFailures | — | `public void JournalFailures ( IList < FailureMessageAccessor > failures )` |
| Method | PostFailure | — | `public void PostFailure ( FailureMessage failure )` |
| Method | ReplaceFailures | — | `public void ReplaceFailures ( FailureMessage failure )` |
| Method | ResolveFailure | — | `public void ResolveFailure ( FailureMessageAccessor failure )` |
| Method | ResolveFailures | — | `public void ResolveFailures ( IList < FailureMessageAccessor > failures )` |
| Method | RollBackPendingTransaction | — | `public TransactionStatus RollBackPendingTransaction ()` |
| Method | SetFailureHandlingOptions | — | `public void SetFailureHandlingOptions ( FailureHandlingOptions options )` |
| Method | SetTransactionName | — | `public void SetTransactionName ( string transactionName )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |