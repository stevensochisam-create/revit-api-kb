---
type: Group
namespace: Autodesk.Revit.DB
version: 2026
members: 13
tags: [revit-api, class]
---

# Group

`Autodesk.Revit.DB.Group` · Revit 2026 · 13 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | GetAvailableAttachedDetailGroupTypeIds | — | `public ISet < ElementId > GetAvailableAttachedDetailGroupTypeIds ()` |
| Method | GetMemberIds | — | `public IList < ElementId > GetMemberIds ()` |
| Method | GetShownAttachedDetailGroupTypeIds | — | `public ISet < ElementId > GetShownAttachedDetailGroupTypeIds ( View view )` |
| Method | HideAllAttachedDetailGroups | — | `public void HideAllAttachedDetailGroups ( View view )` |
| Method | HideAttachedDetailGroups | — | `public void HideAttachedDetailGroups ( View view , ElementId detailGroupTypeId )` |
| Method | IsCompatibleAttachedDetailGroupType | — | `public bool IsCompatibleAttachedDetailGroupType ( View view , ElementId detailGroupTypeId )` |
| Method | ShowAllAttachedDetailGroups | — | `public void ShowAllAttachedDetailGroups ( View view )` |
| Method | ShowAttachedDetailGroups | — | `public void ShowAttachedDetailGroups ( View view , ElementId detailGroupTypeId )` |
| Method | UngroupMembers | — | `public ICollection < ElementId > UngroupMembers ()` |
| Property | AttachedParentId | — | `public ElementId AttachedParentId { get ; }` |
| Property | GroupType | — | `public virtual GroupType GroupType { get ; set ; }` |
| Property | IsAttached | — | `public bool IsAttached { get ; }` |
| Property | Location | — | `public override Location Location { get ; }` |