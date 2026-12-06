---
type: AnalyticalMember
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 18
tags: [revit-api, class]
---

# AnalyticalMember

`Autodesk.Revit.DB.Structure.AnalyticalMember` · Revit 2026 · 18 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanSplit | — | `public bool CanSplit ()` |
| Method | Create | — | `public static AnalyticalMember Create ( Document aDoc , Curve curve )` |
| Method | FlipCurve | — | `public void FlipCurve ()` |
| Method | GetMemberForces | — | `public IList < MemberForces > GetMemberForces ()` |
| Method | GetReleaseConditions | — | `public IList < ReleaseConditions > GetReleaseConditions ()` |
| Method | GetReleaseType | — | `public ReleaseType GetReleaseType ( bool start )` |
| Method | IsValidCurve | — | `public static bool IsValidCurve ( Curve curve )` |
| Method | IsValidSectionTypeId | — | `public bool IsValidSectionTypeId ( ElementId familySymbolId )` |
| Method | SetCurve | — | `public void SetCurve ( Curve curve )` |
| Method | SetMemberForces | — | `` |
| Method | SetMemberForces(Boolean, XYZ, XYZ) | — | `public void SetMemberForces ( bool start , XYZ force , XYZ moment )` |
| Method | SetMemberForces(MemberForces) | — | `public void SetMemberForces ( MemberForces memberForces )` |
| Method | SetReleaseConditions | — | `public void SetReleaseConditions ( ReleaseConditions releaseConditions )` |
| Method | SetReleaseType | — | `public void SetReleaseType ( bool start , ReleaseType releaseType )` |
| Method | Split | — | `public ElementId Split ( double parameter )` |
| Property | CrossSectionRotation | — | `public double CrossSectionRotation { get ; set ; }` |
| Property | SectionTypeId | — | `public ElementId SectionTypeId { get ; set ; }` |
| Property | StructuralSectionShape | — | `public StructuralSectionShape StructuralSectionShape { get ; }` |