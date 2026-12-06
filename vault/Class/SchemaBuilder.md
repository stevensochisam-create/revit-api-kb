---
type: SchemaBuilder
namespace: Autodesk.Revit.DB.ExtensibleStorage
version: 2026
members: 17
tags: [revit-api, class]
---

# SchemaBuilder

`Autodesk.Revit.DB.ExtensibleStorage.SchemaBuilder` · Revit 2026 · 17 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | SchemaBuilder | — | `public SchemaBuilder ( Guid guid )` |
| Method | AcceptableName | — | `public bool AcceptableName ( string name )` |
| Method | AddArrayField | — | `public FieldBuilder AddArrayField ( string fieldName , Type fieldType )` |
| Method | AddMapField | — | `public FieldBuilder AddMapField ( string fieldName , Type keyType , Type valueType )` |
| Method | AddSimpleField | — | `public FieldBuilder AddSimpleField ( string fieldName , Type fieldType )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | Finish | — | `public Schema Finish ()` |
| Method | GUIDIsValid | — | `public static bool GUIDIsValid ( Guid guid )` |
| Method | Ready | — | `public bool Ready ()` |
| Method | SetApplicationGUID | — | `public SchemaBuilder SetApplicationGUID ( Guid applicationGUID )` |
| Method | SetDocumentation | — | `public SchemaBuilder SetDocumentation ( string documentation )` |
| Method | SetReadAccessLevel | — | `public SchemaBuilder SetReadAccessLevel ( AccessLevel readAccessLevel )` |
| Method | SetSchemaName | — | `public SchemaBuilder SetSchemaName ( string schemaName )` |
| Method | SetVendorId | — | `public SchemaBuilder SetVendorId ( string vendorId )` |
| Method | SetWriteAccessLevel | — | `public SchemaBuilder SetWriteAccessLevel ( AccessLevel writeAccessLevel )` |
| Method | VendorIdIsValid | — | `public static bool VendorIdIsValid ( string vendorId )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |