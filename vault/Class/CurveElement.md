---
type: CurveElement
namespace: Autodesk.Revit.DB
version: 2026
members: 18
tags: [revit-api, class]
---

# CurveElement

`Autodesk.Revit.DB.CurveElement` · Revit 2026 · 18 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CreateAreaBasedLoadBoundaryLine | — | `public static CurveElement CreateAreaBasedLoadBoundaryLine ( Document document , Curve curve , ElementId levelId )` |
| Method | CreateAreaBasedLoadBoundaryLines | — | `public static IList < CurveElement > CreateAreaBasedLoadBoundaryLines ( Document document , IList < Curve > curves , ElementId levelId )` |
| Method | GetAdjoinedCurveElements | — | `public ISet < ElementId > GetAdjoinedCurveElements ( int end )` |
| Method | GetAreaBasedLoadBoundaryLineData | — | `public AreaBasedLoadBoundaryLineData GetAreaBasedLoadBoundaryLineData ()` |
| Method | GetLineStyleIds | — | `public ICollection < ElementId > GetLineStyleIds ()` |
| Method | GetTangentLock | — | `public bool GetTangentLock ( int end , ElementId other )` |
| Method | HasTangentJoin | — | `public bool HasTangentJoin ( int end , ElementId other )` |
| Method | HasTangentLocks | — | `public bool HasTangentLocks ( int end )` |
| Method | IsAdjoinedCurveElement | — | `public bool IsAdjoinedCurveElement ( int end , ElementId other )` |
| Method | SetGeometryCurve | — | `public void SetGeometryCurve ( Curve curve , bool overrideJoins )` |
| Method | SetSketchPlaneAndCurve | — | `public void SetSketchPlaneAndCurve ( SketchPlane sketchPlane , Curve curve )` |
| Method | SetTangentLock | — | `public void SetTangentLock ( int end , ElementId other , bool state )` |
| Property | CenterPointReference | — | `public Reference CenterPointReference { get ; }` |
| Property | CurveElementType | — | `public CurveElementType CurveElementType { get ; }` |
| Property | GeometryCurve | — | `public Curve GeometryCurve { get ; set ; }` |
| Property | LineStyle | — | `public Element LineStyle { get ; set ; }` |
| Property | SketchPlane | — | `public virtual SketchPlane SketchPlane { get ; set ; }` |
| Property | SupportsTangentLocks | — | `public bool SupportsTangentLocks { get ; }` |