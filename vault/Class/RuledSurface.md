---
type: RuledSurface
namespace: Autodesk.Revit.DB
version: 2026
members: 9
tags: [revit-api, class]
---

# RuledSurface

`Autodesk.Revit.DB.RuledSurface` · Revit 2026 · 9 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(Curve, Curve) | — | `public static Surface Create ( Curve profileCurve1 , Curve profileCurve2 )` |
| Method | Create(Curve, XYZ) | — | `public static Surface Create ( Curve profileCurve , XYZ point )` |
| Method | GetFirstProfileCurve | — | `public Curve GetFirstProfileCurve ()` |
| Method | GetFirstProfilePoint | — | `public XYZ GetFirstProfilePoint ()` |
| Method | GetSecondProfileCurve | — | `public Curve GetSecondProfileCurve ()` |
| Method | GetSecondProfilePoint | — | `public XYZ GetSecondProfilePoint ()` |
| Method | HasFirstProfilePoint | — | `public bool HasFirstProfilePoint ()` |
| Method | HasSecondProfilePoint | — | `public bool HasSecondProfilePoint ()` |