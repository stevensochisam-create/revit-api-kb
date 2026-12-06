---
type: ConduitSizeSettings
namespace: Autodesk.Revit.DB.Electrical
version: 2026
members: 10
tags: [revit-api, class]
---

# ConduitSizeSettings

`Autodesk.Revit.DB.Electrical.ConduitSizeSettings` · Revit 2026 · 10 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddSize | — | `public void AddSize ( string standardName , ConduitSize sizeInfo )` |
| Method | CreateConduitStandardTypeFromExisingStandardType | — | `public bool CreateConduitStandardTypeFromExisingStandardType ( Document pADoc , string newStandardName , string existingStandardName )` |
| Method | DoesConduitStandardTypeExist | — | `public bool DoesConduitStandardTypeExist ( string standardName )` |
| Method | GetBasicIEnumerator | — | `internal virtual IEnumerator GetBasicIEnumerator ()` |
| Method | GetConduitSizeSettings | — | `public static ConduitSizeSettings GetConduitSizeSettings ( Document aDoc )` |
| Method | GetConduitSizeSettingsIterator | — | `public ConduitSizeSettingIterator GetConduitSizeSettingsIterator ()` |
| Method | GetEnumerator | — | `public virtual IEnumerator < KeyValuePair < string , ConduitSizes >> GetEnumerator ()` |
| Method | GetSizeCount | — | `public int GetSizeCount ( string standardName )` |
| Method | RemoveConduitStandardType | — | `public bool RemoveConduitStandardType ( Document pADoc , string standardName )` |
| Method | RemoveSize | — | `public void RemoveSize ( string standardName , double nominalDiameter )` |