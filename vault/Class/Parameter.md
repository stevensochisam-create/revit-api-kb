---
type: Parameter
namespace: Autodesk.Revit.DB
version: 2026
members: 32
tags: [revit-api, class]
---

# Parameter

`Autodesk.Revit.DB.Parameter` · Revit 2026 · 32 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AsDouble | — | `public double AsDouble ()` |
| Method | AsElementId | — | `public ElementId AsElementId ()` |
| Method | AsInteger | — | `public int AsInteger ()` |
| Method | AsString | — | `public string AsString ()` |
| Method | AsValueString | — | `` |
| Method | AsValueString | — | `public string AsValueString ()` |
| Method | AsValueString(FormatOptions) | — | `public string AsValueString ( FormatOptions formatOptions )` |
| Method | AssociateWithGlobalParameter | — | `public void AssociateWithGlobalParameter ( ElementId gpId )` |
| Method | CanBeAssociatedWithGlobalParameter | — | `public bool CanBeAssociatedWithGlobalParameter ( ElementId gpId )` |
| Method | CanBeAssociatedWithGlobalParameters | — | `public bool CanBeAssociatedWithGlobalParameters ()` |
| Method | ClearValue | — | `public bool ClearValue ()` |
| Method | DissociateFromGlobalParameter | — | `public void DissociateFromGlobalParameter ()` |
| Method | GetAssociatedGlobalParameter | — | `public ElementId GetAssociatedGlobalParameter ()` |
| Method | GetTypeId | — | `public ForgeTypeId GetTypeId ()` |
| Method | GetUnitTypeId | — | `public ForgeTypeId GetUnitTypeId ()` |
| Method | Set | — | `` |
| Method | Set(Double) | — | `public bool Set ( double value )` |
| Method | Set(ElementId) | — | `public bool Set ( ElementId value )` |
| Method | Set(Int32) | — | `public bool Set ( int value )` |
| Method | Set(String) | — | `public bool Set ( string value )` |
| Method | SetMultiple | — | `public static List < Parameter > SetMultiple ( IList < Tuple < Parameter , ParameterValue >> values )` |
| Method | SetValueString | — | `public bool SetValueString ( string valueString )` |
| Property | Definition | — | `public Definition Definition { get ; }` |
| Property | Description | — | `public string Description { get ; set ; }` |
| Property | Element | — | `public Element Element { get ; }` |
| Property | GUID | — | `public Guid GUID { get ; }` |
| Property | HasValue | — | `public bool HasValue { get ; }` |
| Property | Id | — | `public ElementId Id { get ; }` |
| Property | IsReadOnly | — | `public override bool IsReadOnly { get ; }` |
| Property | IsShared | — | `public bool IsShared { get ; }` |
| Property | StorageType | — | `public StorageType StorageType { get ; }` |
| Property | UserModifiable | — | `public bool UserModifiable { get ; }` |