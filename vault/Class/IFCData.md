---
type: IFCData
namespace: Autodesk.Revit.DB.IFC
version: 2026
members: 33
tags: [revit-api, class]
---

# IFCData

`Autodesk.Revit.DB.IFC.IFCData` · Revit 2026 · 33 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | IFCData | — | `public IFCData ( IFCData from )` |
| Method | AsAggregate | — | `public IFCAggregate AsAggregate ()` |
| Method | AsBoolean | — | `public bool AsBoolean ()` |
| Method | AsDouble | — | `public double AsDouble ()` |
| Method | AsInstance | — | `public IFCAnyHandle AsInstance ()` |
| Method | AsInteger | — | `public int AsInteger ()` |
| Method | AsLogical | — | `public IFCLogical AsLogical ()` |
| Method | AsString | — | `public string AsString ()` |
| Method | CreateBinary | — | `public static IFCData CreateBinary ( string value )` |
| Method | CreateBoolean | — | `public static IFCData CreateBoolean ( bool value )` |
| Method | CreateBooleanOfType | — | `public static IFCData CreateBooleanOfType ( bool value , string typeName )` |
| Method | CreateDouble | — | `public static IFCData CreateDouble ( double value )` |
| Method | CreateDoubleOfType | — | `public static IFCData CreateDoubleOfType ( double value , string typeName )` |
| Method | CreateEnumeration | — | `public static IFCData CreateEnumeration ( string value )` |
| Method | CreateIFCAggregate | — | `public static IFCData CreateIFCAggregate ( IFCAggregate value )` |
| Method | CreateIFCAnyHandle | — | `public static IFCData CreateIFCAnyHandle ( IFCAnyHandle value )` |
| Method | CreateInteger | — | `public static IFCData CreateInteger ( int value )` |
| Method | CreateIntegerOfType | — | `public static IFCData CreateIntegerOfType ( int value , string typeName )` |
| Method | CreateLogical | — | `public static IFCData CreateLogical ( IFCLogical value )` |
| Method | CreateLogicalOfType | — | `public static IFCData CreateLogicalOfType ( IFCLogical value , string typeName )` |
| Method | CreateString | — | `public static IFCData CreateString ( string value )` |
| Method | CreateStringOfType | — | `public static IFCData CreateStringOfType ( string value , string typeName )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | Equals | — | `public override bool Equals ( Object obj )` |
| Method | GetHashCode | — | `public override int GetHashCode ()` |
| Method | GetSimpleType | — | `public string GetSimpleType ()` |
| Method | GetTypeList | — | `public IList < string > GetTypeList ()` |
| Method | HasSimpleType | — | `public bool HasSimpleType ()` |
| Method | SetSimpleType | — | `public void SetSimpleType ( string typeName )` |
| Method | SetTypeList | — | `public void SetTypeList ( IList < string > typeList )` |
| Property | HasValue | — | `public bool HasValue { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | PrimitiveType | — | `public IFCDataPrimitiveType PrimitiveType { get ; set ; }` |