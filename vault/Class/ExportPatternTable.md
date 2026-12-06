---
type: ExportPatternTable
namespace: Autodesk.Revit.DB
version: 2026
members: 15
tags: [revit-api, class]
---

# ExportPatternTable

`Autodesk.Revit.DB.ExportPatternTable` · Revit 2026 · 15 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | ExportPatternTable | — | `public ExportPatternTable ()` |
| Method | Add | — | `public void Add ( ExportPatternKey exportPatternKey , ExportPatternInfo exportPatternInfo )` |
| Method | Clear | — | `public void Clear ()` |
| Method | ContainsKey | — | `public bool ContainsKey ( ExportPatternKey exportpatternKey )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetBasicIEnumerator | — | `internal virtual IEnumerator GetBasicIEnumerator ()` |
| Method | GetEnumerator | — | `public virtual IEnumerator < KeyValuePair < ExportPatternKey , ExportPatternInfo >> GetEnumerator ()` |
| Method | GetExportPatternInfo | — | `public ExportPatternInfo GetExportPatternInfo ( ExportPatternKey exportPatternKey )` |
| Method | GetKeys | — | `public IList < ExportPatternKey > GetKeys ()` |
| Method | GetPatternTableIterator | — | `public ExportPatternTableIterator GetPatternTableIterator ()` |
| Method | GetValues | — | `public IList < ExportPatternInfo > GetValues ()` |
| Method | Remove | — | `public void Remove ( ExportPatternKey exportPatternKey )` |
| Property | Count | — | `public int Count { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | Item | — | `public ExportPatternInfo this [ ExportPatternKey patternKey ] { get ; set ; }` |