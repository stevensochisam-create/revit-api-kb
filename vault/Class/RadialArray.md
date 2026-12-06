---
type: RadialArray
namespace: Autodesk.Revit.DB
version: 2026
members: 12
tags: [revit-api, class]
---

# RadialArray

`Autodesk.Revit.DB.RadialArray` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | ArrayElementWithoutAssociation | — | `public static ICollection < ElementId > ArrayElementWithoutAssociation ( Document aDoc , View dBView , ElementId id , int count , Line axis , double angle , ArrayAnchorMember anchorMember )` |
| Method | ArrayElementsWithoutAssociation | — | `public static ICollection < ElementId > ArrayElementsWithoutAssociation ( Document aDoc , View dBView , ICollection < ElementId > ids , int count , Line axis , double angle , ArrayAnchorMember anchorMember )` |
| Method | Create | — | `` |
| Method | Create(Document, View, ElementId, Int32, Line, Double, ArrayAnchorMember) | — | `public static RadialArray Create ( Document aDoc , View dBView , ElementId id , int count , Line axis , double angle , ArrayAnchorMember anchorMember )` |
| Method | Create(Document, View, ICollection<ElementId>, Int32, Line, Double, ArrayAnchorMember) | — | `public static RadialArray Create ( Document aDoc , View dBView , ICollection < ElementId > ids , int count , Line axis , double angle , ArrayAnchorMember anchorMember )` |
| Method | GetCopiedMemberIds | — | `public override ICollection < ElementId > GetCopiedMemberIds ()` |
| Method | GetMinimumSize | — | `public static int GetMinimumSize ( Document document )` |
| Method | GetNumberOfMembersIncludingPlaceholders | — | `public int GetNumberOfMembersIncludingPlaceholders ()` |
| Method | GetOriginalMemberIds | — | `public override ICollection < ElementId > GetOriginalMemberIds ()` |
| Method | IsRotationAngleValid | — | `public static bool IsRotationAngleValid ( double angle )` |
| Method | IsValidNumberOfMembers | — | `public static bool IsValidNumberOfMembers ( int count , Document pADoc )` |
| Property | NumMembers | — | `public override int NumMembers { get ; set ; }` |