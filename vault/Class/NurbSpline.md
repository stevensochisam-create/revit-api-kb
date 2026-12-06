---
type: NurbSpline
namespace: Autodesk.Revit.DB
version: 2026
members: 12
tags: [revit-api, class]
---

# NurbSpline

`Autodesk.Revit.DB.NurbSpline` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `public static NurbSpline Create ( HermiteSpline hermiteSpline )` |
| Method | CreateCurve | — | `` |
| Method | CreateCurve(HermiteSpline) | — | `public static Curve CreateCurve ( HermiteSpline hermiteSpline )` |
| Method | CreateCurve(IList<XYZ>, IList<Double>) | — | `public static Curve CreateCurve ( IList < XYZ > controlPoints , IList < double > weights )` |
| Method | CreateCurve(Int32, IList<Double>, IList<XYZ>) | — | `public static Curve CreateCurve ( int degree , IList < double > knots , IList < XYZ > controlPoints )` |
| Method | CreateCurve(Int32, IList<Double>, IList<XYZ>, IList<Double>) | — | `public static Curve CreateCurve ( int degree , IList < double > knots , IList < XYZ > controlPoints , IList < double > weights )` |
| Method | SetControlPointsAndWeights | — | `public void SetControlPointsAndWeights ( IList < XYZ > ctrlPoints , DoubleArray weights )` |
| Property | CtrlPoints | — | `public IList < XYZ > CtrlPoints { get ; }` |
| Property | Degree | — | `public int Degree { get ; }` |
| Property | Knots | — | `public DoubleArray Knots { get ; set ; }` |
| Property | Weights | — | `public DoubleArray Weights { get ; }` |
| Property | isRational | — | `public bool isRational { get ; }` |