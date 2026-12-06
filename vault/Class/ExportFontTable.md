---
type: ExportFontTable
namespace: Autodesk.Revit.DB
version: 2026
members: 15
tags: [revit-api, class]
---

# ExportFontTable

`Autodesk.Revit.DB.ExportFontTable` · Revit 2026 · 15 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | ExportFontTable | — | `public ExportFontTable ()` |
| Method | Add | — | `public void Add ( ExportFontKey exportFontKey , ExportFontInfo exportFontInfo )` |
| Method | Clear | — | `public void Clear ()` |
| Method | ContainsKey | — | `public bool ContainsKey ( ExportFontKey exportfontKey )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetBasicIEnumerator | — | `internal virtual IEnumerator GetBasicIEnumerator ()` |
| Method | GetEnumerator | — | `public virtual IEnumerator < KeyValuePair < ExportFontKey , ExportFontInfo >> GetEnumerator ()` |
| Method | GetExportFontInfo | — | `public ExportFontInfo GetExportFontInfo ( ExportFontKey exportFontKey )` |
| Method | GetFontTableIterator | — | `public ExportFontTableIterator GetFontTableIterator ()` |
| Method | GetKeys | — | `public IList < ExportFontKey > GetKeys ()` |
| Method | GetValues | — | `public IList < ExportFontInfo > GetValues ()` |
| Method | Remove | — | `public void Remove ( ExportFontKey exportFontKey )` |
| Property | Count | — | `public int Count { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | Item | — | `public ExportFontInfo this [ ExportFontKey fontKey ] { get ; set ; }` |