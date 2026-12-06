---
type: FabricationRodInfo
namespace: Autodesk.Revit.DB
version: 2026
members: 18
tags: [revit-api, class]
---

# FabricationRodInfo

`Autodesk.Revit.DB.FabricationRodInfo` · Revit 2026 · 18 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AttachToHanger | — | `public void AttachToHanger ( ElementId hangerId , int rodIndex , XYZ position )` |
| Method | AttachToStructure | — | `public void AttachToStructure ()` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetBearerExtension | — | `public double GetBearerExtension ( int rodIndex )` |
| Method | GetRodAttachedElementId | — | `public LinkElementId GetRodAttachedElementId ( int rodIndex )` |
| Method | GetRodEndPosition | — | `public XYZ GetRodEndPosition ( int rodIndex )` |
| Method | GetRodLength | — | `public double GetRodLength ( int rodIndex )` |
| Method | GetRodStructureExtension | — | `public double GetRodStructureExtension ( int rodIndex )` |
| Method | IsRodLockedWithHost | — | `public bool IsRodLockedWithHost ( int rodIndex )` |
| Method | SetBearerExtension | — | `public void SetBearerExtension ( int rodIndex , double length )` |
| Method | SetRodEndPosition | — | `public void SetRodEndPosition ( int rodIndex , XYZ position )` |
| Method | SetRodLength | — | `public bool SetRodLength ( int rodIndex , double newLength )` |
| Method | SetRodLockedWithHost | — | `public void SetRodLockedWithHost ( int rodIndex , bool locked )` |
| Method | SetRodStructureExtension | — | `public bool SetRodStructureExtension ( int rodIndex , double extension )` |
| Property | CanRodsBeHosted | — | `public bool CanRodsBeHosted { get ; set ; }` |
| Property | IsAttachedToStructure | — | `public bool IsAttachedToStructure { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | RodCount | — | `public int RodCount { get ; }` |