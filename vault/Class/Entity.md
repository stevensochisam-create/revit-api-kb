---
type: Entity
namespace: Autodesk.Revit.DB.ExtensibleStorage
version: 2026
members: 26
tags: [revit-api, class]
---

# Entity

`Autodesk.Revit.DB.ExtensibleStorage.Entity` · Revit 2026 · 26 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | Entity | — | `` |
| Constructor | Entity | — | `public Entity ()` |
| Constructor | Entity(Entity) | — | `public Entity ( Entity other )` |
| Constructor | Entity(Guid) | — | `public Entity ( Guid schemaGUID )` |
| Constructor | Entity(Schema) | — | `public Entity ( Schema schema )` |
| Method | Clear | — | `` |
| Method | Clear(Field) | — | `public void Clear ( Field field )` |
| Method | Clear(String) | — | `public void Clear ( string fieldName )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | Get | — | `` |
| Method | Get<FieldType>(Field) | — | `public FieldType Get <FieldType>( Field field )` |
| Method | Get<FieldType>(Field, ForgeTypeId) | — | `public FieldType Get <FieldType>( Field field , ForgeTypeId unitTypeId )` |
| Method | Get<FieldType>(String) | — | `public FieldType Get <FieldType>( string fieldName )` |
| Method | Get<FieldType>(String, ForgeTypeId) | — | `public FieldType Get <FieldType>( string fieldName , ForgeTypeId unitTypeId )` |
| Method | IsValid | — | `public bool IsValid ()` |
| Method | ReadAccessGranted | — | `public bool ReadAccessGranted ()` |
| Method | RecognizedField | — | `public bool RecognizedField ( Field field )` |
| Method | Set | — | `` |
| Method | Set<FieldType>(Field, FieldType) | — | `public void Set <FieldType>( Field field , FieldType value )` |
| Method | Set<FieldType>(Field, FieldType, ForgeTypeId) | — | `public void Set <FieldType>( Field field , FieldType value , ForgeTypeId unitTypeId )` |
| Method | Set<FieldType>(String, FieldType) | — | `public void Set <FieldType>( string fieldName , FieldType value )` |
| Method | Set<FieldType>(String, FieldType, ForgeTypeId) | — | `public void Set <FieldType>( string fieldName , FieldType value , ForgeTypeId unitTypeId )` |
| Method | WriteAccessGranted | — | `public bool WriteAccessGranted ()` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | Schema | — | `public Schema Schema { get ; }` |
| Property | SchemaGUID | — | `public Guid SchemaGUID { get ; }` |