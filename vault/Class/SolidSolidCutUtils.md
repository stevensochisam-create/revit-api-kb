---
type: SolidSolidCutUtils
namespace: Autodesk.Revit.DB
version: 2026
members: 11
tags: [revit-api, class]
---

# SolidSolidCutUtils

`Autodesk.Revit.DB.SolidSolidCutUtils` · Revit 2026 · 11 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddCutBetweenSolids | — | `` |
| Method | AddCutBetweenSolids(Document, Element, Element) | — | `public static void AddCutBetweenSolids ( Document document , Element solidToBeCut , Element cuttingSolid )` |
| Method | AddCutBetweenSolids(Document, Element, Element, Boolean) | — | `public static void AddCutBetweenSolids ( Document document , Element solidToBeCut , Element cuttingSolid , bool splitFacesOfCuttingSolid )` |
| Method | CanElementCutElement | — | `public static bool CanElementCutElement ( Element cuttingElement , Element cutElement , out CutFailureReason reason )` |
| Method | CutExistsBetweenElements | — | `public static bool CutExistsBetweenElements ( Element first , Element second , out bool firstCutsSecond )` |
| Method | GetCuttingSolids | — | `public static ICollection < ElementId > GetCuttingSolids ( Element element )` |
| Method | GetSolidsBeingCut | — | `public static ICollection < ElementId > GetSolidsBeingCut ( Element element )` |
| Method | IsAllowedForSolidCut | — | `public static bool IsAllowedForSolidCut ( Element element )` |
| Method | IsElementFromAppropriateContext | — | `public static bool IsElementFromAppropriateContext ( Element element )` |
| Method | RemoveCutBetweenSolids | — | `public static void RemoveCutBetweenSolids ( Document document , Element first , Element second )` |
| Method | SplitFacesOfCuttingSolid | — | `public static void SplitFacesOfCuttingSolid ( Element first , Element second , bool split )` |