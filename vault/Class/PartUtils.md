---
type: PartUtils
namespace: Autodesk.Revit.DB
version: 2026
members: 28
tags: [revit-api, class]
---

# PartUtils

`Autodesk.Revit.DB.PartUtils` · Revit 2026 · 28 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AreElementsValidForCreateParts | — | `public static bool AreElementsValidForCreateParts ( Document document , ICollection < ElementId > elementIds )` |
| Method | ArePartsValidForDivide | — | `public static bool ArePartsValidForDivide ( Document document , ICollection < ElementId > elementIdsToDivide )` |
| Method | ArePartsValidForMerge | — | `public static bool ArePartsValidForMerge ( Document document , ICollection < ElementId > partIds )` |
| Method | CreateMergedPart | — | `public static PartMaker CreateMergedPart ( Document document , ICollection < ElementId > partIds )` |
| Method | CreateParts | — | `` |
| Method | CreateParts(Document, ICollection<ElementId>) | — | `public static void CreateParts ( Document document , ICollection < ElementId > elementIds )` |
| Method | CreateParts(Document, ICollection<LinkElementId>) | — | `public static void CreateParts ( Document document , ICollection < LinkElementId > hostOrLinkElementIds )` |
| Method | DivideParts | — | `public static PartMaker DivideParts ( Document document , ICollection < ElementId > elementIdsToDivide , ICollection < ElementId > intersectingReferenceIds , IList < Curve > curveArray , ElementId sketchPlaneId )` |
| Method | FindMergeableClusters | — | `public static IList < ICollection < ElementId >> FindMergeableClusters ( Document doc , ICollection < ElementId > partIds )` |
| Method | GetAssociatedPartMaker | — | `` |
| Method | GetAssociatedPartMaker(Document, ElementId) | — | `public static PartMaker GetAssociatedPartMaker ( Document hostDocument , ElementId elementId )` |
| Method | GetAssociatedPartMaker(Document, LinkElementId) | — | `public static PartMaker GetAssociatedPartMaker ( Document hostDocument , LinkElementId hostOrLinkElementId )` |
| Method | GetAssociatedParts | — | `` |
| Method | GetAssociatedParts(Document, ElementId, Boolean, Boolean) | — | `public static ICollection < ElementId > GetAssociatedParts ( Document hostDocument , ElementId elementId , bool includePartsWithAssociatedParts , bool includeAllChildren )` |
| Method | GetAssociatedParts(Document, LinkElementId, Boolean, Boolean) | — | `public static ICollection < ElementId > GetAssociatedParts ( Document hostDocument , LinkElementId hostOrLinkElementId , bool includePartsWithAssociatedParts , bool includeAllChildren )` |
| Method | GetChainLengthToOriginal | — | `public static int GetChainLengthToOriginal ( Part part )` |
| Method | GetMergedParts | — | `public static ICollection < ElementId > GetMergedParts ( Part part )` |
| Method | GetPartMakerMethodToDivideVolumeFW | — | `public static PartMakerMethodToDivideVolumes GetPartMakerMethodToDivideVolumeFW ( PartMaker partMaker )` |
| Method | GetSplittingCurves | — | `` |
| Method | GetSplittingCurves(Document, ElementId) | — | `public static IList < Curve > GetSplittingCurves ( Document document , ElementId partId )` |
| Method | GetSplittingCurves(Document, ElementId, Plane) | — | `public static IList < Curve > GetSplittingCurves ( Document document , ElementId partId , out Plane sketchPlane )` |
| Method | GetSplittingElements | — | `public static ISet < ElementId > GetSplittingElements ( Document document , ElementId partId )` |
| Method | HasAssociatedParts | — | `` |
| Method | HasAssociatedParts(Document, ElementId) | — | `public static bool HasAssociatedParts ( Document hostDocument , ElementId elementId )` |
| Method | HasAssociatedParts(Document, LinkElementId) | — | `public static bool HasAssociatedParts ( Document hostDocument , LinkElementId hostOrLinkElementId )` |
| Method | IsMergedPart | — | `public static bool IsMergedPart ( Part part )` |
| Method | IsPartDerivedFromLink | — | `public static bool IsPartDerivedFromLink ( Part dPart )` |
| Method | IsValidForCreateParts | — | `public static bool IsValidForCreateParts ( Document document , LinkElementId hostOrLinkElementId )` |