---
type: FamilyItemFactory
namespace: Autodesk.Revit.Creation
version: 2026
members: 37
tags: [revit-api, class]
---

# FamilyItemFactory

`Autodesk.Revit.Creation.FamilyItemFactory` · Revit 2026 · 37 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | NewAngularDimension | — | `` |
| Method | NewAngularDimension(View, Arc, Reference, Reference) | — | `public Dimension NewAngularDimension ( View view , Arc arc , Reference firstRef , Reference secondRef )` |
| Method | NewAngularDimension(View, Arc, Reference, Reference, DimensionType) | — | `public Dimension NewAngularDimension ( View view , Arc arc , Reference firstRef , Reference secondRef , DimensionType dimensionType )` |
| Method | NewArcLengthDimension | — | `` |
| Method | NewArcLengthDimension(View, Arc, Reference, Reference, Reference) | — | `public Dimension NewArcLengthDimension ( View view , Arc arc , Reference arcRef , Reference firstRef , Reference secondRef )` |
| Method | NewArcLengthDimension(View, Arc, Reference, Reference, Reference, DimensionType) | — | `public Dimension NewArcLengthDimension ( View view , Arc arc , Reference arcRef , Reference firstRef , Reference secondRef , DimensionType dimensionType )` |
| Method | NewBlend | — | `public Blend NewBlend ( bool isSolid , CurveArray profile1 , CurveArray profile2 , SketchPlane sketchPlane )` |
| Method | NewControl | — | `public Control NewControl ( ControlShape controlShape , View view , XYZ origin )` |
| Method | NewCurveByPoints | — | `public CurveByPoints NewCurveByPoints ( ReferencePointArray points )` |
| Method | NewDiameterDimension | — | `public Dimension NewDiameterDimension ( View view , Reference arcRef , XYZ origin )` |
| Method | NewExtrusion | — | `public Extrusion NewExtrusion ( bool isSolid , CurveArrArray profile , SketchPlane sketchPlane , double end )` |
| Method | NewExtrusionForm | — | `public Form NewExtrusionForm ( bool isSolid , ReferenceArray profile , XYZ direction )` |
| Method | NewFormByCap | — | `public Form NewFormByCap ( bool isSolid , ReferenceArray profile )` |
| Method | NewFormByThickenSingleSurface | — | `public Form NewFormByThickenSingleSurface ( bool isSolid , Form singleSurfaceForm , XYZ thickenDir )` |
| Method | NewLinearDimension | — | `` |
| Method | NewLinearDimension(View, Line, ReferenceArray) | — | `public Dimension NewLinearDimension ( View view , Line line , ReferenceArray references )` |
| Method | NewLinearDimension(View, Line, ReferenceArray, DimensionType) | — | `public Dimension NewLinearDimension ( View view , Line line , ReferenceArray references , DimensionType dimensionType )` |
| Method | NewLoftForm | — | `public Form NewLoftForm ( bool isSolid , ReferenceArrayArray profiles )` |
| Method | NewModelText | — | `public ModelText NewModelText ( string text , ModelTextType modelTextType , SketchPlane sketchPlane , XYZ position , HorizontalAlign horizontalAlign , double depth )` |
| Method | NewOpening | — | `public Opening NewOpening ( Element host , CurveArray profile )` |
| Method | NewRadialDimension | — | `` |
| Method | NewRadialDimension(View, Reference, XYZ) | — | `public Dimension NewRadialDimension ( View view , Reference arcRef , XYZ origin )` |
| Method | NewRadialDimension(View, Reference, XYZ, DimensionType) | — | `public Dimension NewRadialDimension ( View view , Reference arcRef , XYZ origin , DimensionType dimensionType )` |
| Method | NewReferencePoint | — | `` |
| Method | NewReferencePoint(PointElementReference) | — | `public ReferencePoint NewReferencePoint ( PointElementReference A_0 )` |
| Method | NewReferencePoint(Transform) | — | `public ReferencePoint NewReferencePoint ( Transform A_0 )` |
| Method | NewReferencePoint(XYZ) | — | `public ReferencePoint NewReferencePoint ( XYZ A_0 )` |
| Method | NewRevolution | — | `public Revolution NewRevolution ( bool isSolid , CurveArrArray profile , SketchPlane sketchPlane , Line axis , double startAngle , double endAngle )` |
| Method | NewRevolveForms | — | `public FormArray NewRevolveForms ( bool isSolid , ReferenceArray profile , Reference axis , double startAngle , double endAngle )` |
| Method | NewSweep | — | `` |
| Method | NewSweep(Boolean, CurveArray, SketchPlane, SweepProfile, Int32, ProfilePlaneLocation) | — | `public Sweep NewSweep ( bool isSolid , CurveArray path , SketchPlane pathPlane , SweepProfile profile , int profileLocationCurveIndex , ProfilePlaneLocation profilePlaneLocation )` |
| Method | NewSweep(Boolean, ReferenceArray, SweepProfile, Int32, ProfilePlaneLocation) | — | `public Sweep NewSweep ( bool isSolid , ReferenceArray path , SweepProfile profile , int profileLocationCurveIndex , ProfilePlaneLocation profilePlaneLocation )` |
| Method | NewSweptBlend | — | `` |
| Method | NewSweptBlend(Boolean, Curve, SketchPlane, SweepProfile, SweepProfile) | — | `public SweptBlend NewSweptBlend ( bool isSolid , Curve path , SketchPlane pathPlane , SweepProfile bottomProfile , SweepProfile topProfile )` |
| Method | NewSweptBlend(Boolean, Reference, SweepProfile, SweepProfile) | — | `public SweptBlend NewSweptBlend ( bool isSolid , Reference path , SweepProfile bottomProfile , SweepProfile topProfile )` |
| Method | NewSweptBlendForm | — | `public Form NewSweptBlendForm ( bool isSolid , ReferenceArray path , ReferenceArrayArray profiles )` |
| Method | NewSymbolicCurve | — | `public SymbolicCurve NewSymbolicCurve ( Curve curve , SketchPlane sketchPlane )` |