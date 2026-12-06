---
type: Outline
namespace: Autodesk.Revit.DB
version: 2026
members: 15
tags: [revit-api, class]
---

# Outline

`Autodesk.Revit.DB.Outline` · Revit 2026 · 15 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | Outline | — | `` |
| Constructor | Outline(Outline) | — | `public Outline ( Outline other )` |
| Constructor | Outline(XYZ, XYZ) | — | `public Outline ( XYZ minimumPoint , XYZ maximumPoint )` |
| Method | AddPoint | — | `public void AddPoint ( XYZ point )` |
| Method | Contains | — | `public bool Contains ( XYZ point , double tolerance )` |
| Method | ContainsOtherOutline | — | `public bool ContainsOtherOutline ( Outline otherOutline , double tolerance )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetDiagonalLength | — | `public double GetDiagonalLength ()` |
| Method | Intersects | — | `public bool Intersects ( Outline outline , double tolerance )` |
| Method | IsScaleValid | — | `public bool IsScaleValid ( double scale )` |
| Method | Scale | — | `public void Scale ( double scale )` |
| Property | IsEmpty | — | `public bool IsEmpty { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | MaximumPoint | — | `public XYZ MaximumPoint { get ; set ; }` |
| Property | MinimumPoint | — | `public XYZ MinimumPoint { get ; set ; }` |