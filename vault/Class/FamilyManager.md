---
type: FamilyManager
namespace: Autodesk.Revit.DB
version: 2026
members: 43
tags: [revit-api, class]
---

# FamilyManager

`Autodesk.Revit.DB.FamilyManager` · Revit 2026 · 43 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddParameter | — | `` |
| Method | AddParameter(ExternalDefinition, ForgeTypeId, Boolean) | — | `public FamilyParameter AddParameter ( ExternalDefinition familyDefinition , ForgeTypeId groupTypeId , bool isInstance )` |
| Method | AddParameter(String, ForgeTypeId, Category, Boolean) | — | `public FamilyParameter AddParameter ( string parameterName , ForgeTypeId groupTypeId , Category familyCategory , bool isInstance )` |
| Method | AddParameter(String, ForgeTypeId, ForgeTypeId, Boolean) | — | `public FamilyParameter AddParameter ( string parameterName , ForgeTypeId groupTypeId , ForgeTypeId specTypeId , bool isInstance )` |
| Method | AssociateElementParameterToFamilyParameter | — | `public void AssociateElementParameterToFamilyParameter ( Parameter elementParameter , FamilyParameter familyParameter )` |
| Method | CanElementParameterBeAssociated | — | `public bool CanElementParameterBeAssociated ( Parameter elementParameter )` |
| Method | DeleteCurrentType | — | `public void DeleteCurrentType ()` |
| Method | GetAssociatedFamilyParameter | — | `public FamilyParameter GetAssociatedFamilyParameter ( Parameter elementParameter )` |
| Method | GetParameter | — | `public FamilyParameter GetParameter ( ForgeTypeId parameterTypeId )` |
| Method | GetParameters | — | `public IList < FamilyParameter > GetParameters ()` |
| Method | IsParameterLockable | — | `public bool IsParameterLockable ( FamilyParameter familyParameter )` |
| Method | IsParameterLocked | — | `public bool IsParameterLocked ( FamilyParameter familyParameter )` |
| Method | IsUserAssignableParameterGroup | — | `public bool IsUserAssignableParameterGroup ( ForgeTypeId groupTypeId )` |
| Method | MakeInstance | — | `public void MakeInstance ( FamilyParameter familyParameter )` |
| Method | MakeNonReporting | — | `public void MakeNonReporting ( FamilyParameter familyParameter )` |
| Method | MakeReporting | — | `public void MakeReporting ( FamilyParameter familyParameter )` |
| Method | MakeType | — | `public void MakeType ( FamilyParameter familyParameter )` |
| Method | NewType | — | `public FamilyType NewType ( string typeName )` |
| Method | RemoveParameter | — | `public void RemoveParameter ( FamilyParameter familyParameter )` |
| Method | RenameCurrentType | — | `public void RenameCurrentType ( string typeName )` |
| Method | RenameParameter | — | `public void RenameParameter ( FamilyParameter familyParameter , string name )` |
| Method | ReorderParameters | — | `public void ReorderParameters ( IList < FamilyParameter > parameters )` |
| Method | ReplaceParameter | — | `` |
| Method | ReplaceParameter(FamilyParameter, ExternalDefinition, ForgeTypeId, Boolean) | — | `public FamilyParameter ReplaceParameter ( FamilyParameter currentParameter , ExternalDefinition familyDefinition , ForgeTypeId groupTypeId , bool isInstance )` |
| Method | ReplaceParameter(FamilyParameter, String, ForgeTypeId, Boolean) | — | `public FamilyParameter ReplaceParameter ( FamilyParameter currentParameter , string parameterName , ForgeTypeId groupTypeId , bool isInstance )` |
| Method | Set | — | `` |
| Method | Set(FamilyParameter, Double) | — | `public void Set ( FamilyParameter familyParameter , double value )` |
| Method | Set(FamilyParameter, ElementId) | — | `public void Set ( FamilyParameter familyParameter , ElementId value )` |
| Method | Set(FamilyParameter, Int32) | — | `public void Set ( FamilyParameter familyParameter , int value )` |
| Method | Set(FamilyParameter, String) | — | `public void Set ( FamilyParameter familyParameter , string value )` |
| Method | SetDescription | — | `public void SetDescription ( FamilyParameter familyParameter , string description )` |
| Method | SetFormula | — | `public void SetFormula ( FamilyParameter familyParameter , string formula )` |
| Method | SetParameterLocked | — | `public void SetParameterLocked ( FamilyParameter familyParameter , bool locked )` |
| Method | SetValueString | — | `public void SetValueString ( FamilyParameter familyParameter , string value )` |
| Method | SortParameters | — | `public void SortParameters ( ParametersOrder order )` |
| Property | CurrentType | — | `public FamilyType CurrentType { get ; set ; }` |
| Property | Parameter | — | `` |
| Property | Parameter(BuiltInParameter) | — | `public FamilyParameter this [ BuiltInParameter parameterId ] { get ; }` |
| Property | Parameter(Definition) | — | `public FamilyParameter this [ Definition definition ] { get ; }` |
| Property | Parameter(Guid) | — | `public FamilyParameter this [ Guid guid ] { get ; }` |
| Property | Parameter(String) | — | `public FamilyParameter this [ string parameterName ] { get ; }` |
| Property | Parameters | — | `public FamilyParameterSet Parameters { get ; }` |
| Property | Types | — | `public FamilyTypeSet Types { get ; }` |