---
type: JoinGeometryUtils
namespace: Autodesk.Revit.DB
version: 2026
members: 6
tags: [revit-api, class]
---

# JoinGeometryUtils

`Autodesk.Revit.DB.JoinGeometryUtils` · Revit 2026 · 6 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AreElementsJoined | — | `public static bool AreElementsJoined ( Document document , Element firstElement , Element secondElement )` |
| Method | GetJoinedElements | — | `public static ICollection < ElementId > GetJoinedElements ( Document document , Element element )` |
| Method | IsCuttingElementInJoin | — | `public static bool IsCuttingElementInJoin ( Document document , Element firstElement , Element secondElement )` |
| Method | JoinGeometry | — | `public static void JoinGeometry ( Document document , Element firstElement , Element secondElement )` |
| Method | SwitchJoinOrder | — | `public static void SwitchJoinOrder ( Document document , Element firstElement , Element secondElement )` |
| Method | UnjoinGeometry | — | `public static void UnjoinGeometry ( Document document , Element firstElement , Element secondElement )` |