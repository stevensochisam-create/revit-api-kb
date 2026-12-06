---
type: Schema
namespace: Autodesk.Revit.DB.ExtensibleStorage
version: 2026
members: 15
tags: [revit-api, class]
---

# Schema

`Autodesk.Revit.DB.ExtensibleStorage.Schema` · Revit 2026 · 15 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetField | — | `public Field GetField ( string name )` |
| Method | ListFields | — | `public IList < Field > ListFields ()` |
| Method | ListSchemas | — | `public static IList < Schema > ListSchemas ()` |
| Method | Lookup | — | `public static Schema Lookup ( Guid guid )` |
| Method | ReadAccessGranted | — | `public bool ReadAccessGranted ()` |
| Method | WriteAccessGranted | — | `public bool WriteAccessGranted ()` |
| Property | ApplicationGUID | — | `public Guid ApplicationGUID { get ; }` |
| Property | Documentation | — | `public string Documentation { get ; }` |
| Property | GUID | — | `public Guid GUID { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | ReadAccessLevel | — | `public AccessLevel ReadAccessLevel { get ; }` |
| Property | SchemaName | — | `public string SchemaName { get ; }` |
| Property | VendorId | — | `public string VendorId { get ; }` |
| Property | WriteAccessLevel | — | `public AccessLevel WriteAccessLevel { get ; }` |