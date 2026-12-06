---
type: Surface
namespace: Autodesk.Revit.DB
version: 2026
members: 6
tags: [revit-api, class]
---

# Surface

`Autodesk.Revit.DB.Surface` · Revit 2026 · 6 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetBoundingBoxUV | — | `public BoundingBoxUV GetBoundingBoxUV ()` |
| Method | Project | — | `public void Project ( XYZ point , out UV uv , out double distance )` |
| Method | ProjectWithGuessPoint | — | `public void ProjectWithGuessPoint ( XYZ point , UV guessUV , out UV uv , out double distance )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | OrientationMatchesParametricOrientation | — | `public bool OrientationMatchesParametricOrientation { get ; }` |