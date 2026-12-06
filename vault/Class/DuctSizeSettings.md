---
type: DuctSizeSettings
namespace: Autodesk.Revit.DB.Mechanical
version: 2026
members: 8
tags: [revit-api, class]
---

# DuctSizeSettings

`Autodesk.Revit.DB.Mechanical.DuctSizeSettings` · Revit 2026 · 8 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddSize | — | `public void AddSize ( DuctShape shape , MEPSize sizeInfo )` |
| Method | GetBasicIEnumerator | — | `internal virtual IEnumerator GetBasicIEnumerator ()` |
| Method | GetDuctSizeSettingIterator | — | `public DuctSizeSettingIterator GetDuctSizeSettingIterator ()` |
| Method | GetDuctSizeSettings | — | `public static DuctSizeSettings GetDuctSizeSettings ( Document aDoc )` |
| Method | GetEnumerator | — | `public virtual IEnumerator < KeyValuePair < DuctShape , DuctSizes >> GetEnumerator ()` |
| Method | GetSizeCount | — | `public int GetSizeCount ( DuctShape shape )` |
| Method | RemoveSize | — | `public void RemoveSize ( DuctShape shape , double nominalDiameter )` |
| Property | Item | — | `public DuctSizes this [ DuctShape ductShape ] { get ; }` |