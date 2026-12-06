---
type: Transaction
namespace: Autodesk.Revit.DB
version: 2026
members: 21
tags: [revit-api, class]
---

# Transaction

`Autodesk.Revit.DB.Transaction` · Revit 2026 · 21 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | Transaction | — | `` |
| Constructor | Transaction(Document) | — | `public Transaction ( Document document )` |
| Constructor | Transaction(Document, String) | — | `public Transaction ( Document document , string name )` |
| Method | Commit | — | `` |
| Method | Commit | — | `public TransactionStatus Commit ()` |
| Method | Commit(FailureHandlingOptions) | — | `public TransactionStatus Commit ( FailureHandlingOptions options )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetFailureHandlingOptions | — | `public FailureHandlingOptions GetFailureHandlingOptions ()` |
| Method | GetName | — | `public string GetName ()` |
| Method | GetStatus | — | `public TransactionStatus GetStatus ()` |
| Method | HasEnded | — | `public bool HasEnded ()` |
| Method | HasStarted | — | `public bool HasStarted ()` |
| Method | RollBack | — | `` |
| Method | RollBack | — | `public TransactionStatus RollBack ()` |
| Method | RollBack(FailureHandlingOptions) | — | `public TransactionStatus RollBack ( FailureHandlingOptions options )` |
| Method | SetFailureHandlingOptions | — | `public void SetFailureHandlingOptions ( FailureHandlingOptions options )` |
| Method | SetName | — | `public void SetName ( string name )` |
| Method | Start | — | `` |
| Method | Start | — | `public TransactionStatus Start ()` |
| Method | Start(String) | — | `public TransactionStatus Start ( string name )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |