---
type: CurveLoop
namespace: Autodesk.Revit.DB
version: 2026
members: 27
tags: [revit-api, class]
---

# CurveLoop

`Autodesk.Revit.DB.CurveLoop` · Revit 2026 · 27 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | CurveLoop | — | `public CurveLoop ()` |
| Method | Append | — | `public void Append ( Curve curve )` |
| Method | Create | — | `public static CurveLoop Create ( IList < Curve > curves )` |
| Method | CreateViaCopy | — | `public static CurveLoop CreateViaCopy ( CurveLoop original )` |
| Method | CreateViaOffset | — | `` |
| Method | CreateViaOffset(CurveLoop, Double, XYZ) | — | `public static CurveLoop CreateViaOffset ( CurveLoop original , double offsetDist , XYZ normal )` |
| Method | CreateViaOffset(CurveLoop, IList<Double>, XYZ) | — | `public static CurveLoop CreateViaOffset ( CurveLoop original , IList < double > offsetDists , XYZ normal )` |
| Method | CreateViaThicken | — | `` |
| Method | CreateViaThicken(Curve, Double, XYZ) | — | `public static CurveLoop CreateViaThicken ( Curve pCurve , double thickness , XYZ normal )` |
| Method | CreateViaThicken(CurveLoop, Double, XYZ) | — | `public static CurveLoop CreateViaThicken ( CurveLoop curveLoop , double thickness , XYZ normal )` |
| Method | CreateViaTransform | — | `public static CurveLoop CreateViaTransform ( CurveLoop curveLoop , Transform transform )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | Flip | — | `public void Flip ()` |
| Method | GetBasicIEnumerator | — | `internal virtual IEnumerator GetBasicIEnumerator ()` |
| Method | GetCurveLoopIterator | — | `public CurveLoopIterator GetCurveLoopIterator ()` |
| Method | GetEnumerator | — | `public virtual IEnumerator < Curve > GetEnumerator ()` |
| Method | GetExactLength | — | `public double GetExactLength ()` |
| Method | GetPlane | — | `public Plane GetPlane ()` |
| Method | GetRectangularHeight | — | `public double GetRectangularHeight ( Plane plane )` |
| Method | GetRectangularWidth | — | `public double GetRectangularWidth ( Plane plane )` |
| Method | HasPlane | — | `public bool HasPlane ()` |
| Method | IsCounterclockwise | — | `public bool IsCounterclockwise ( XYZ normal )` |
| Method | IsOpen | — | `public bool IsOpen ()` |
| Method | IsRectangular | — | `public bool IsRectangular ( Plane plane )` |
| Method | NumberOfCurves | — | `public int NumberOfCurves ()` |
| Method | Transform | — | `public void Transform ( Transform transform )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |