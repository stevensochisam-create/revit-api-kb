---
type: ItemFactoryBase
namespace: Autodesk.Revit.Creation
version: 2026
members: 24
tags: [revit-api, class]
---

# ItemFactoryBase

`Autodesk.Revit.Creation.ItemFactoryBase` · Revit 2026 · 24 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | NewAlignment | — | `public Dimension NewAlignment ( View view , Reference reference1 , Reference reference2 )` |
| Method | NewDetailCurve | — | `public DetailCurve NewDetailCurve ( View view , Curve geometryCurve )` |
| Method | NewDetailCurveArray | — | `public DetailCurveArray NewDetailCurveArray ( View view , CurveArray geometryCurveArray )` |
| Method | NewDimension | — | `` |
| Method | NewDimension(View, Line, ReferenceArray) | — | `public Dimension NewDimension ( View view , Line line , ReferenceArray references )` |
| Method | NewDimension(View, Line, ReferenceArray, DimensionType) | — | `public Dimension NewDimension ( View view , Line line , ReferenceArray references , DimensionType dimensionType )` |
| Method | NewFamilyInstance | — | `` |
| Method | NewFamilyInstance(Face, Line, FamilySymbol) | — | `public FamilyInstance NewFamilyInstance ( Face face , Line position , FamilySymbol symbol )` |
| Method | NewFamilyInstance(Face, XYZ, XYZ, FamilySymbol) | — | `public FamilyInstance NewFamilyInstance ( Face face , XYZ location , XYZ referenceDirection , FamilySymbol symbol )` |
| Method | NewFamilyInstance(Line, FamilySymbol, View) | — | `public FamilyInstance NewFamilyInstance ( Line line , FamilySymbol symbol , View specView )` |
| Method | NewFamilyInstance(Reference, Line, FamilySymbol) | — | `public FamilyInstance NewFamilyInstance ( Reference reference , Line position , FamilySymbol symbol )` |
| Method | NewFamilyInstance(Reference, XYZ, XYZ, FamilySymbol) | — | `public FamilyInstance NewFamilyInstance ( Reference reference , XYZ location , XYZ referenceDirection , FamilySymbol symbol )` |
| Method | NewFamilyInstance(XYZ, FamilySymbol, Element, StructuralType) | — | `public FamilyInstance NewFamilyInstance ( XYZ location , FamilySymbol symbol , Element host , StructuralType structuralType )` |
| Method | NewFamilyInstance(XYZ, FamilySymbol, Level, StructuralType) | — | `public FamilyInstance NewFamilyInstance ( XYZ location , FamilySymbol symbol , Level level , StructuralType structuralType )` |
| Method | NewFamilyInstance(XYZ, FamilySymbol, StructuralType) | — | `public FamilyInstance NewFamilyInstance ( XYZ location , FamilySymbol symbol , StructuralType structuralType )` |
| Method | NewFamilyInstance(XYZ, FamilySymbol, View) | — | `public FamilyInstance NewFamilyInstance ( XYZ origin , FamilySymbol symbol , View specView )` |
| Method | NewFamilyInstance(XYZ, FamilySymbol, XYZ, Element, StructuralType) | — | `public FamilyInstance NewFamilyInstance ( XYZ location , FamilySymbol symbol , XYZ referenceDirection , Element host , StructuralType structuralType )` |
| Method | NewFamilyInstances2 | — | `public ICollection < ElementId > NewFamilyInstances2 ( List < FamilyInstanceCreationData > dataList )` |
| Method | NewGroup | — | `public Group NewGroup ( ICollection < ElementId > elementIds )` |
| Method | NewModelCurve | — | `public ModelCurve NewModelCurve ( Curve geometryCurve , SketchPlane sketchPlane )` |
| Method | NewModelCurveArray | — | `public ModelCurveArray NewModelCurveArray ( CurveArray geometryCurveArray , SketchPlane sketchPlane )` |
| Method | NewReferencePlane | — | `public ReferencePlane NewReferencePlane ( XYZ bubbleEnd , XYZ freeEnd , XYZ cutVec , View pView )` |
| Method | NewReferencePlane2 | — | `public ReferencePlane NewReferencePlane2 ( XYZ bubbleEnd , XYZ freeEnd , XYZ thirdPnt , View pView )` |
| Method | PlaceGroup | — | `public Group PlaceGroup ( XYZ location , GroupType groupType )` |