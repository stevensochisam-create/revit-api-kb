---
type: ComponentRepeater
namespace: Autodesk.Revit.DB
version: 2026
members: 8
tags: [revit-api, class]
---

# ComponentRepeater

`Autodesk.Revit.DB.ComponentRepeater` · Revit 2026 · 8 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanElementBeRepeated | — | `public static bool CanElementBeRepeated ( Document ADoc , ElementId elementId )` |
| Method | GetBasicIEnumerator | — | `internal virtual IEnumerator GetBasicIEnumerator ()` |
| Method | GetEnumerator | — | `public virtual IEnumerator < ComponentRepeaterSlot > GetEnumerator ()` |
| Method | IsTypeValidForRepeater | — | `public bool IsTypeValidForRepeater ( ElementId typeId )` |
| Method | RemoveRepeaters | — | `public static ISet < ElementId > RemoveRepeaters ( Document document , ISet < ElementId > elementIds )` |
| Method | RepeatElements | — | `public static IList < ComponentRepeater > RepeatElements ( Document document , ICollection < ElementId > elementIds )` |
| Property | DefaultFamilyType | — | `public ElementId DefaultFamilyType { get ; set ; }` |
| Property | DimensionCount | — | `public int DimensionCount { get ; }` |