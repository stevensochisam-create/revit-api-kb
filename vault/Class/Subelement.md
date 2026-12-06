---
type: Subelement
namespace: Autodesk.Revit.DB
version: 2026
members: 21
tags: [revit-api, class]
---

# Subelement

`Autodesk.Revit.DB.Subelement` · Revit 2026 · 21 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanHaveTypeAssigned | — | `public bool CanHaveTypeAssigned ()` |
| Method | ChangeTypeId | — | `public void ChangeTypeId ( ElementId typeId )` |
| Method | Create | — | `public static Subelement Create ( Document aDoc , Reference reference )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetAllParameters | — | `public IList < ElementId > GetAllParameters ()` |
| Method | GetBoundingBox | — | `public BoundingBoxXYZ GetBoundingBox ( View dbView )` |
| Method | GetGeometryObject | — | `public GeometryObject GetGeometryObject ( View dbView )` |
| Method | GetParameterValue | — | `public ParameterValue GetParameterValue ( ElementId parameterId )` |
| Method | GetReference | — | `public Reference GetReference ()` |
| Method | GetValidTypes | — | `public ISet < ElementId > GetValidTypes ()` |
| Method | HasParameter | — | `public bool HasParameter ( ElementId parameterId )` |
| Method | IsParameterModifiable | — | `public bool IsParameterModifiable ( ElementId parameterId )` |
| Method | IsValidSubelementReference | — | `public static bool IsValidSubelementReference ( Document aDoc , Reference reference )` |
| Method | IsValidType | — | `public bool IsValidType ( ElementId typeId )` |
| Method | SetParameterValue | — | `public void SetParameterValue ( ElementId parameterId , ParameterValue pValue )` |
| Property | Category | — | `public Category Category { get ; }` |
| Property | Document | — | `public Document Document { get ; }` |
| Property | Element | — | `public Element Element { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | TypeId | — | `public ElementId TypeId { get ; }` |
| Property | UniqueId | — | `public string UniqueId { get ; }` |