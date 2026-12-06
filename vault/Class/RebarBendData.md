---
type: RebarBendData
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 30
tags: [revit-api, class]
---

# RebarBendData

`Autodesk.Revit.DB.Structure.RebarBendData` · Revit 2026 · 30 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | RebarBendData | — | `` |
| Constructor | RebarBendData | — | `public RebarBendData ()` |
| Constructor | RebarBendData(RebarBarType, RebarHookType, RebarHookType, RebarStyle, RebarHookOrientation, RebarHookOrientation) | — | `[ ObsoleteAttribute ("This constructor is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarBendData(RebarBarType barType, RebarStyle style, BarTerminationsData barTerminationsData)` |
| Constructor | RebarBendData(RebarBarType, RebarStyle, BarTerminationsData) | — | `public RebarBendData ( RebarBarType barType , RebarStyle style , BarTerminationsData barTerminationsData )` |
| Method | Dispose | — | `public void Dispose ()` |
| Property | BarModelDiameter | — | `public double BarModelDiameter { get ; set ; }` |
| Property | BarNominalDiameter | — | `public double BarNominalDiameter { get ; set ; }` |
| Property | BendRadius | — | `public double BendRadius { get ; set ; }` |
| Property | CrankAngledLength0 | — | `public double CrankAngledLength0 { get ; }` |
| Property | CrankAngledLength1 | — | `public double CrankAngledLength1 { get ; }` |
| Property | CrankLength0 | — | `public double CrankLength0 { get ; }` |
| Property | CrankLength1 | — | `public double CrankLength1 { get ; }` |
| Property | CrankOffsetLength0 | — | `public double CrankOffsetLength0 { get ; }` |
| Property | CrankOffsetLength1 | — | `public double CrankOffsetLength1 { get ; }` |
| Property | CrankRatio0 | — | `public double CrankRatio0 { get ; }` |
| Property | CrankRatio1 | — | `public double CrankRatio1 { get ; }` |
| Property | CrankStraightLength0 | — | `public double CrankStraightLength0 { get ; }` |
| Property | CrankStraightLength1 | — | `public double CrankStraightLength1 { get ; }` |
| Property | HookAngle0 | — | `public int HookAngle0 { get ; set ; }` |
| Property | HookAngle1 | — | `public int HookAngle1 { get ; set ; }` |
| Property | HookBendRadius | — | `public double HookBendRadius { get ; set ; }` |
| Property | HookLength0 | — | `public double HookLength0 { get ; set ; }` |
| Property | HookLength1 | — | `public double HookLength1 { get ; set ; }` |
| Property | HookOrient0 | — | `[ ObsoleteAttribute ("This property is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarBendData.TerminationOrientation0 instead.")] public RebarHookOrientation HookOrient0 { get ;` |
| Property | HookOrient1 | — | `[ ObsoleteAttribute ("This property is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarBendData.TerminationOrientation1 instead.")] public RebarHookOrientation HookOrient1 { get ;` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | TerminationOrientation0 | — | `public RebarTerminationOrientation TerminationOrientation0 { get ; set ; }` |
| Property | TerminationOrientation1 | — | `public RebarTerminationOrientation TerminationOrientation1 { get ; set ; }` |
| Property | TerminationRotationAngle0 | — | `public double TerminationRotationAngle0 { get ; set ; }` |
| Property | TerminationRotationAngle1 | — | `public double TerminationRotationAngle1 { get ; set ; }` |