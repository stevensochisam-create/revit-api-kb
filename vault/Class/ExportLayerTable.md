---
type: ExportLayerTable
namespace: Autodesk.Revit.DB
version: 2026
members: 16
tags: [revit-api, class]
---

# ExportLayerTable

`Autodesk.Revit.DB.ExportLayerTable` · Revit 2026 · 16 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | ExportLayerTable | — | `public ExportLayerTable ()` |
| Method | Add | — | `public void Add ( ExportLayerKey exportLayerKey , ExportLayerInfo exportLayerInfo )` |
| Method | Clear | — | `public void Clear ()` |
| Method | ContainsKey | — | `public bool ContainsKey ( ExportLayerKey exportlayerKey )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetAvaliableLayerModifierTypes | — | `public static IList < ModifierType > GetAvaliableLayerModifierTypes ( Document document , ExportLayerKey exportLayerKey )` |
| Method | GetBasicIEnumerator | — | `internal virtual IEnumerator GetBasicIEnumerator ()` |
| Method | GetEnumerator | — | `public virtual IEnumerator < KeyValuePair < ExportLayerKey , ExportLayerInfo >> GetEnumerator ()` |
| Method | GetExportLayerInfo | — | `public ExportLayerInfo GetExportLayerInfo ( ExportLayerKey exportLayerKey )` |
| Method | GetKeys | — | `public IList < ExportLayerKey > GetKeys ()` |
| Method | GetLayerTableIterator | — | `public ExportLayerTableIterator GetLayerTableIterator ()` |
| Method | GetValues | — | `public IList < ExportLayerInfo > GetValues ()` |
| Method | Remove | — | `public void Remove ( ExportLayerKey exportLayerKey )` |
| Property | Count | — | `public int Count { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | Item | — | `public ExportLayerInfo this [ ExportLayerKey layerKey ] { get ; set ; }` |