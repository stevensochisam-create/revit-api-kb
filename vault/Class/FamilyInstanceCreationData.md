---
type: FamilyInstanceCreationData
namespace: Autodesk.Revit.Creation
version: 2026
members: 13
tags: [revit-api, class]
---

# FamilyInstanceCreationData

`Autodesk.Revit.Creation.FamilyInstanceCreationData` · Revit 2026 · 13 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | FamilyInstanceCreationData | — | `` |
| Constructor | FamilyInstanceCreationData(Curve, FamilySymbol, Level, StructuralType) | — | `public FamilyInstanceCreationData ( Curve curve , FamilySymbol symbol , Level level , StructuralType structuralType )` |
| Constructor | FamilyInstanceCreationData(Face, Line, FamilySymbol) | — | `public FamilyInstanceCreationData ( Face face , Line position , FamilySymbol symbol )` |
| Constructor | FamilyInstanceCreationData(Face, XYZ, XYZ, FamilySymbol) | — | `public FamilyInstanceCreationData ( Face face , XYZ location , XYZ referenceDirection , FamilySymbol symbol )` |
| Constructor | FamilyInstanceCreationData(FamilySymbol, IList<XYZ>) | — | `public FamilyInstanceCreationData ( FamilySymbol symbol , IList < XYZ > adaptivePoints )` |
| Constructor | FamilyInstanceCreationData(Object) | — | `public FamilyInstanceCreationData ( Object proxy )` |
| Constructor | FamilyInstanceCreationData(XYZ, FamilySymbol, Element, Level, StructuralType) | — | `public FamilyInstanceCreationData ( XYZ location , FamilySymbol symbol , Element host , Level level , StructuralType structuralType )` |
| Constructor | FamilyInstanceCreationData(XYZ, FamilySymbol, Element, StructuralType) | — | `public FamilyInstanceCreationData ( XYZ location , FamilySymbol symbol , Element host , StructuralType structuralType )` |
| Constructor | FamilyInstanceCreationData(XYZ, FamilySymbol, Level, StructuralType) | — | `public FamilyInstanceCreationData ( XYZ location , FamilySymbol symbol , Level level , StructuralType structuralType )` |
| Constructor | FamilyInstanceCreationData(XYZ, FamilySymbol, StructuralType) | — | `public FamilyInstanceCreationData ( XYZ location , FamilySymbol symbol , StructuralType structuralType )` |
| Constructor | FamilyInstanceCreationData(XYZ, FamilySymbol, XYZ, Element, StructuralType) | — | `public FamilyInstanceCreationData ( XYZ location , FamilySymbol symbol , XYZ referenceDirection , Element host , StructuralType structuralType )` |
| Property | Axis | — | `public Line Axis { get ; set ; }` |
| Property | RotateAngle | — | `public double RotateAngle { get ; set ; }` |