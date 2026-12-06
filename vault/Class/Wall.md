---
type: Wall
namespace: Autodesk.Revit.DB
version: 2026
members: 35
tags: [revit-api, class]
---

# Wall

`Autodesk.Revit.DB.Wall` · Revit 2026 · 35 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddAttachment | — | `public void AddAttachment ( ElementId targetId , AttachmentLocation attachmentLocation )` |
| Method | AllowWrappingAtLocation | — | `public void AllowWrappingAtLocation ( int locationIndex )` |
| Method | CanHaveProfileSketch | — | `public bool CanHaveProfileSketch ()` |
| Method | Create | — | `` |
| Method | Create(Document, Curve, ElementId, Boolean) | — | `public static Wall Create ( Document document , Curve curve , ElementId levelId , bool structural )` |
| Method | Create(Document, Curve, ElementId, ElementId, Double, Double, Boolean, Boolean) | — | `public static Wall Create ( Document document , Curve curve , ElementId wallTypeId , ElementId levelId , double height , double offset , bool flip , bool structural )` |
| Method | Create(Document, IList<Curve>, Boolean) | — | `public static Wall Create ( Document document , IList < Curve > profile , bool structural )` |
| Method | Create(Document, IList<Curve>, ElementId, ElementId, Boolean) | — | `public static Wall Create ( Document document , IList < Curve > profile , ElementId wallTypeId , ElementId levelId , bool structural )` |
| Method | Create(Document, IList<Curve>, ElementId, ElementId, Boolean, XYZ) | — | `public static Wall Create ( Document document , IList < Curve > profile , ElementId wallTypeId , ElementId levelId , bool structural , XYZ normal )` |
| Method | CreateProfileSketch | — | `public Sketch CreateProfileSketch ()` |
| Method | DisallowWrappingAtLocation | — | `public void DisallowWrappingAtLocation ( int locationIndex )` |
| Method | Flip | — | `public void Flip ()` |
| Method | GetAttachmentIds | — | `public IList < ElementId > GetAttachmentIds ( AttachmentLocation attachmentLocation )` |
| Method | GetStackedWallMemberIds | — | `public IList < ElementId > GetStackedWallMemberIds ()` |
| Method | GetValidWrappingLocationIndices | — | `public IList < int > GetValidWrappingLocationIndices ()` |
| Method | GetWrappingLocationAsCurveParameter | — | `public double GetWrappingLocationAsCurveParameter ( int locationIndex )` |
| Method | GetWrappingLocationAsReferences | — | `public IList < Reference > GetWrappingLocationAsReferences ( int locationIndex )` |
| Method | IsValidTargetAttachment | — | `public static bool IsValidTargetAttachment ( Document doc , ElementId targetId )` |
| Method | IsWallCrossSectionValid | — | `public bool IsWallCrossSectionValid ( WallCrossSection wallCrossSection )` |
| Method | IsWrappingAtLocationAllowed | — | `public bool IsWrappingAtLocationAllowed ( int locationIndex )` |
| Method | RemoveAttachment | — | `` |
| Method | RemoveAttachment(ElementId) | — | `public void RemoveAttachment ( ElementId targetId )` |
| Method | RemoveAttachment(ElementId, AttachmentLocation) | — | `public void RemoveAttachment ( ElementId targetId , AttachmentLocation attachmentLocation )` |
| Method | RemoveProfileSketch | — | `public void RemoveProfileSketch ()` |
| Property | CrossSection | — | `public WallCrossSection CrossSection { get ; set ; }` |
| Property | CurtainGrid | — | `public CurtainGrid CurtainGrid { get ; }` |
| Property | Flipped | — | `public bool Flipped { get ; }` |
| Property | IsStackedWall | — | `public bool IsStackedWall { get ; }` |
| Property | IsStackedWallMember | — | `public bool IsStackedWallMember { get ; }` |
| Property | Orientation | — | `public XYZ Orientation { get ; }` |
| Property | SketchId | — | `public ElementId SketchId { get ; }` |
| Property | StackedWallOwnerId | — | `public ElementId StackedWallOwnerId { get ; }` |
| Property | StructuralUsage | — | `public StructuralWallUsage StructuralUsage { get ; set ; }` |
| Property | WallType | — | `public WallType WallType { get ; set ; }` |
| Property | Width | — | `public double Width { get ; }` |