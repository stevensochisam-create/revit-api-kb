---
type: GeometryCreationUtilities
namespace: Autodesk.Revit.DB
version: 2026
members: 19
tags: [revit-api, class]
---

# GeometryCreationUtilities

`Autodesk.Revit.DB.GeometryCreationUtilities` · Revit 2026 · 19 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CreateBlendGeometry | — | `` |
| Method | CreateBlendGeometry(CurveLoop, CurveLoop, ICollection<VertexPair>) | — | `public static Solid CreateBlendGeometry ( CurveLoop firstLoop , CurveLoop secondLoop , ICollection < VertexPair > vertexPairs )` |
| Method | CreateBlendGeometry(CurveLoop, CurveLoop, ICollection<VertexPair>, SolidOptions) | — | `public static Solid CreateBlendGeometry ( CurveLoop firstLoop , CurveLoop secondLoop , ICollection < VertexPair > vertexPairs , SolidOptions solidOptions )` |
| Method | CreateExtrusionGeometry | — | `` |
| Method | CreateExtrusionGeometry(IList<CurveLoop>, XYZ, Double) | — | `public static Solid CreateExtrusionGeometry ( IList < CurveLoop > profileLoops , XYZ extrusionDir , double extrusionDist )` |
| Method | CreateExtrusionGeometry(IList<CurveLoop>, XYZ, Double, SolidOptions) | — | `public static Solid CreateExtrusionGeometry ( IList < CurveLoop > profileLoops , XYZ extrusionDir , double extrusionDist , SolidOptions solidOptions )` |
| Method | CreateFixedReferenceSweptGeometry | — | `` |
| Method | CreateFixedReferenceSweptGeometry(CurveLoop, Int32, Double, IList<CurveLoop>, XYZ) | — | `public static Solid CreateFixedReferenceSweptGeometry ( CurveLoop sweepPath , int pathAttachmentCrvIdx , double pathAttachmentParam , IList < CurveLoop > profileLoops , XYZ fixedReferenceDirection )` |
| Method | CreateFixedReferenceSweptGeometry(CurveLoop, Int32, Double, IList<CurveLoop>, XYZ, SolidOptions) | — | `public static Solid CreateFixedReferenceSweptGeometry ( CurveLoop sweepPath , int pathAttachmentCrvIdx , double pathAttachmentParam , IList < CurveLoop > profileLoops , XYZ fixedReferenceDirection , SolidOptions solidOpt` |
| Method | CreateLoftGeometry | — | `public static Solid CreateLoftGeometry ( IList < CurveLoop > profileLoops , SolidOptions solidOptions )` |
| Method | CreateRevolvedGeometry | — | `` |
| Method | CreateRevolvedGeometry(Frame, IList<CurveLoop>, Double, Double) | — | `public static Solid CreateRevolvedGeometry ( Frame coordinateFrame , IList < CurveLoop > profileLoops , double startAngle , double endAngle )` |
| Method | CreateRevolvedGeometry(Frame, IList<CurveLoop>, Double, Double, SolidOptions) | — | `public static Solid CreateRevolvedGeometry ( Frame coordinateFrame , IList < CurveLoop > profileLoops , double startAngle , double endAngle , SolidOptions solidOptions )` |
| Method | CreateSweptBlendGeometry | — | `` |
| Method | CreateSweptBlendGeometry(Curve, IList<Double>, IList<CurveLoop>, IList<ICollection<VertexPair>>) | — | `public static Solid CreateSweptBlendGeometry ( Curve pathCurve , IList < double > pathParams , IList < CurveLoop > profileLoops , IList < ICollection < VertexPair >> vertexPairs )` |
| Method | CreateSweptBlendGeometry(Curve, IList<Double>, IList<CurveLoop>, IList<ICollection<VertexPair>>, SolidOptions) | — | `public static Solid CreateSweptBlendGeometry ( Curve pathCurve , IList < double > pathParams , IList < CurveLoop > profileLoops , IList < ICollection < VertexPair >> vertexPairs , SolidOptions solidOptions )` |
| Method | CreateSweptGeometry | — | `` |
| Method | CreateSweptGeometry(CurveLoop, Int32, Double, IList<CurveLoop>) | — | `public static Solid CreateSweptGeometry ( CurveLoop sweepPath , int pathAttachmentCrvIdx , double pathAttachmentParam , IList < CurveLoop > profileLoops )` |
| Method | CreateSweptGeometry(CurveLoop, Int32, Double, IList<CurveLoop>, SolidOptions) | — | `public static Solid CreateSweptGeometry ( CurveLoop sweepPath , int pathAttachmentCrvIdx , double pathAttachmentParam , IList < CurveLoop > profileLoops , SolidOptions solidOptions )` |