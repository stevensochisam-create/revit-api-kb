---
type: IndependentTag
namespace: Autodesk.Revit.DB
version: 2026
members: 33
tags: [revit-api, class]
---

# IndependentTag

`Autodesk.Revit.DB.IndependentTag` · Revit 2026 · 33 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddReferences | — | `public void AddReferences ( IList < Reference > referencesToTag )` |
| Method | CanLeaderEndConditionBeAssigned | — | `public bool CanLeaderEndConditionBeAssigned ( LeaderEndCondition leaderEndCondition )` |
| Method | Create | — | `` |
| Method | Create(Document, ElementId, ElementId, Reference, Boolean, TagOrientation, XYZ) | — | `public static IndependentTag Create ( Document document , ElementId symId , ElementId ownerDBViewId , Reference referenceToTag , bool addLeader , TagOrientation tagOrientation , XYZ pnt )` |
| Method | Create(Document, ElementId, Reference, Boolean, TagMode, TagOrientation, XYZ) | — | `public static IndependentTag Create ( Document document , ElementId ownerDBViewId , Reference referenceToTag , bool addLeader , TagMode tagMode , TagOrientation tagOrientation , XYZ pnt )` |
| Method | GetLeaderElbow | — | `public XYZ GetLeaderElbow ( Reference referenceTagged )` |
| Method | GetLeaderEnd | — | `public XYZ GetLeaderEnd ( Reference referenceTagged )` |
| Method | GetTaggedElementIds | — | `public ICollection < LinkElementId > GetTaggedElementIds ()` |
| Method | GetTaggedLocalElementIds | — | `public ISet < ElementId > GetTaggedLocalElementIds ()` |
| Method | GetTaggedLocalElements | — | `public ICollection < Element > GetTaggedLocalElements ()` |
| Method | GetTaggedReferences | — | `public IList < Reference > GetTaggedReferences ()` |
| Method | HasLeaderElbow | — | `public bool HasLeaderElbow ( Reference referenceTagged )` |
| Method | HasTagBehavior | — | `public bool HasTagBehavior ()` |
| Method | HasTagText | — | `public bool HasTagText ()` |
| Method | IsLeaderVisible | — | `public bool IsLeaderVisible ( Reference referenceTagged )` |
| Method | IsTaggedOnSubelement | — | `public bool IsTaggedOnSubelement ()` |
| Method | RemoveReferences | — | `public void RemoveReferences ( IList < Reference > referencesToRemove )` |
| Method | SetIsLeaderVisible | — | `public void SetIsLeaderVisible ( Reference referenceTagged , bool visible )` |
| Method | SetLeaderElbow | — | `public void SetLeaderElbow ( Reference referenceTagged , XYZ elbowPosition )` |
| Method | SetLeaderEnd | — | `public void SetLeaderEnd ( Reference referenceTagged , XYZ pointEnd )` |
| Property | HasLeader | — | `public bool HasLeader { get ; set ; }` |
| Property | IsMaterialTag | — | `public bool IsMaterialTag { get ; }` |
| Property | IsMulticategoryTag | — | `public bool IsMulticategoryTag { get ; }` |
| Property | IsOrphaned | — | `public bool IsOrphaned { get ; }` |
| Property | LeaderEndCondition | — | `public LeaderEndCondition LeaderEndCondition { get ; set ; }` |
| Property | LeadersPresentationMode | — | `public LeadersPresentationMode LeadersPresentationMode { get ; set ; }` |
| Property | MergeElbows | — | `public bool MergeElbows { get ; set ; }` |
| Property | MultiLeader | — | `public bool MultiLeader { get ; }` |
| Property | MultiReferenceAnnotationId | — | `public ElementId MultiReferenceAnnotationId { get ; }` |
| Property | RotationAngle | — | `public double RotationAngle { get ; set ; }` |
| Property | TagHeadPosition | — | `public XYZ TagHeadPosition { get ; set ; }` |
| Property | TagOrientation | — | `public TagOrientation TagOrientation { get ; set ; }` |
| Property | TagText | — | `public string TagText { get ; }` |