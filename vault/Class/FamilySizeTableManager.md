---
type: FamilySizeTableManager
namespace: Autodesk.Revit.DB
version: 2026
members: 11
tags: [revit-api, class]
---

# FamilySizeTableManager

`Autodesk.Revit.DB.FamilySizeTableManager` · Revit 2026 · 11 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CreateFamilySizeTableManager | — | `public static bool CreateFamilySizeTableManager ( Document document , ElementId familyId )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | ExportSizeTable | — | `public bool ExportSizeTable ( string tableName , string filePath )` |
| Method | GetAllSizeTableNames | — | `public IList < string > GetAllSizeTableNames ()` |
| Method | GetFamilySizeTableManager | — | `public static FamilySizeTableManager GetFamilySizeTableManager ( Document document , ElementId familyId )` |
| Method | GetSizeTable | — | `public FamilySizeTable GetSizeTable ( string tableName )` |
| Method | HasSizeTable | — | `public bool HasSizeTable ( string tableName )` |
| Method | ImportSizeTable | — | `public bool ImportSizeTable ( Document document , string filePath , FamilySizeTableErrorInfo errorInfo )` |
| Method | RemoveSizeTable | — | `public bool RemoveSizeTable ( string tableName )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | NumberOfSizeTables | — | `public int NumberOfSizeTables { get ; }` |