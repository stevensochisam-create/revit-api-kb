---
type: BeamSystem
namespace: Autodesk.Revit.DB
version: 2026
members: 15
tags: [revit-api, class]
---

# BeamSystem

`Autodesk.Revit.DB.BeamSystem` · Revit 2026 · 15 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | BeamBelongsTo | — | `public static BeamSystem BeamBelongsTo ( FamilyInstance beam )` |
| Method | Create | — | `` |
| Method | Create(Document, IList<Curve>, Level, Int32, Boolean) | — | `public static BeamSystem Create ( Document document , IList < Curve > profile , Level level , int curveIndexForDirection , bool is3d )` |
| Method | Create(Document, IList<Curve>, Level, XYZ, Boolean) | — | `public static BeamSystem Create ( Document document , IList < Curve > profile , Level level , XYZ direction , bool is3d )` |
| Method | Create(Document, IList<Curve>, SketchPlane, Int32) | — | `public static BeamSystem Create ( Document document , IList < Curve > profile , SketchPlane sketchPlane , int curveIndexForDirection )` |
| Method | Create(Document, IList<Curve>, SketchPlane, XYZ, Boolean) | — | `public static BeamSystem Create ( Document document , IList < Curve > profile , SketchPlane sketchPlane , XYZ direction , bool is3d )` |
| Method | DropBeamSystem | — | `public static void DropBeamSystem ( BeamSystem beamSystem )` |
| Method | GetBeamIds | — | `public ICollection < ElementId > GetBeamIds ()` |
| Property | BeamSystemType | — | `public BeamSystemType BeamSystemType { get ; set ; }` |
| Property | BeamType | — | `public FamilySymbol BeamType { get ; set ; }` |
| Property | Direction | — | `public XYZ Direction { get ; }` |
| Property | Elevation | — | `public double Elevation { get ; set ; }` |
| Property | LayoutRule | — | `public LayoutRule LayoutRule { get ; set ; }` |
| Property | Level | — | `public Level Level { get ; set ; }` |
| Property | Profile | — | `public CurveArray Profile { get ; set ; }` |