---
type: TableSectionData
namespace: Autodesk.Revit.DB
version: 2026
members: 87
tags: [revit-api, class]
---

# TableSectionData

`Autodesk.Revit.DB.TableSectionData` · Revit 2026 · 87 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AllowOverrideCellStyle | — | `public bool AllowOverrideCellStyle ( int nRow , int nCol )` |
| Method | CanInsertColumn | — | `public bool CanInsertColumn ( int nIndex )` |
| Method | CanInsertRow | — | `public bool CanInsertRow ( int nIndex )` |
| Method | CanRemoveColumn | — | `public bool CanRemoveColumn ( int nIndex )` |
| Method | CanRemoveRow | — | `public bool CanRemoveRow ( int nIndex )` |
| Method | ClearCell | — | `public void ClearCell ( int nRow , int nCol )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetCellCalculatedValue | — | `` |
| Method | GetCellCalculatedValue(Int32) | — | `public TableCellCalculatedValueData GetCellCalculatedValue ( int nCol )` |
| Method | GetCellCalculatedValue(Int32, Int32) | — | `public TableCellCalculatedValueData GetCellCalculatedValue ( int nRow , int nCol )` |
| Method | GetCellCategoryId | — | `` |
| Method | GetCellCategoryId(Int32) | — | `public ElementId GetCellCategoryId ( int nCol )` |
| Method | GetCellCategoryId(Int32, Int32) | — | `public ElementId GetCellCategoryId ( int nRow , int nCol )` |
| Method | GetCellCombinedParameters | — | `` |
| Method | GetCellCombinedParameters(Int32) | — | `public IList < TableCellCombinedParameterData > GetCellCombinedParameters ( int nCol )` |
| Method | GetCellCombinedParameters(Int32, Int32) | — | `public IList < TableCellCombinedParameterData > GetCellCombinedParameters ( int nRow , int nCol )` |
| Method | GetCellFormatOptions | — | `` |
| Method | GetCellFormatOptions(Int32, Document) | — | `public FormatOptions GetCellFormatOptions ( int nCol , Document dcument )` |
| Method | GetCellFormatOptions(Int32, Int32, Document) | — | `public FormatOptions GetCellFormatOptions ( int nRow , int nCol , Document document )` |
| Method | GetCellParamId | — | `` |
| Method | GetCellParamId(Int32) | — | `public ElementId GetCellParamId ( int nCol )` |
| Method | GetCellParamId(Int32, Int32) | — | `public ElementId GetCellParamId ( int nRow , int nCol )` |
| Method | GetCellSpec | — | `public ForgeTypeId GetCellSpec ( int nRow , int nCol )` |
| Method | GetCellText | — | `public string GetCellText ( int nRow , int nCol )` |
| Method | GetCellType | — | `` |
| Method | GetCellType(Int32) | — | `public CellType GetCellType ( int nCol )` |
| Method | GetCellType(Int32, Int32) | — | `public CellType GetCellType ( int nRow , int nCol )` |
| Method | GetColumnWidth | — | `public double GetColumnWidth ( int nCol )` |
| Method | GetColumnWidthInPixels | — | `public int GetColumnWidthInPixels ( int nCol )` |
| Method | GetCustomFieldId | — | `public Guid GetCustomFieldId ( int row , int col )` |
| Method | GetMergedCell | — | `public TableMergedCell GetMergedCell ( int nRow , int nCol )` |
| Method | GetRowHeight | — | `public double GetRowHeight ( int nRow )` |
| Method | GetRowHeightInPixels | — | `public int GetRowHeightInPixels ( int nRow )` |
| Method | GetTableCellStyle | — | `public TableCellStyle GetTableCellStyle ( int nRow , int nCol )` |
| Method | InsertColumn | — | `public void InsertColumn ( int index )` |
| Method | InsertImage | — | `public void InsertImage ( int nRow , int nColumn , ElementId imageSymbolId )` |
| Method | InsertRow | — | `public void InsertRow ( int nIndex )` |
| Method | IsAcceptableParamIdAndCategoryId | — | `` |
| Method | IsAcceptableParamIdAndCategoryId(ElementId, ElementId) | — | `public bool IsAcceptableParamIdAndCategoryId ( ElementId paramId , ElementId categoryId )` |
| Method | IsAcceptableParamIdAndCategoryId(Int32, ElementId, ElementId) | — | `public bool IsAcceptableParamIdAndCategoryId ( int nRow , ElementId paramId , ElementId categoryId )` |
| Method | IsCellFormattable | — | `public bool IsCellFormattable ( int nRow , int nCol )` |
| Method | IsCellOverridden | — | `` |
| Method | IsCellOverridden(Int32) | — | `public bool IsCellOverridden ( int nCol )` |
| Method | IsCellOverridden(Int32, Int32) | — | `public bool IsCellOverridden ( int nRow , int nCol )` |
| Method | IsDataOutOfDate | — | `public bool IsDataOutOfDate ()` |
| Method | IsValidColumnNumber | — | `public bool IsValidColumnNumber ( int nCol )` |
| Method | IsValidImageSymbolId | — | `public bool IsValidImageSymbolId ( ElementId imageSymbolId )` |
| Method | IsValidRowNumber | — | `public bool IsValidRowNumber ( int nRow )` |
| Method | MergeCells | — | `public void MergeCells ( TableMergedCell mergedCell )` |
| Method | RefreshData | — | `public bool RefreshData ()` |
| Method | RemoveColumn | — | `public void RemoveColumn ( int nIndex )` |
| Method | RemoveRow | — | `public void RemoveRow ( int nIndex )` |
| Method | ResetCellOverride | — | `` |
| Method | ResetCellOverride(Int32) | — | `public void ResetCellOverride ( int nCol )` |
| Method | ResetCellOverride(Int32, Int32) | — | `public void ResetCellOverride ( int nRow , int nCol )` |
| Method | SetCellCalculatedValue | — | `` |
| Method | SetCellCalculatedValue(Int32, Int32, TableCellCalculatedValueData) | — | `public void SetCellCalculatedValue ( int nRow , int nCol , TableCellCalculatedValueData pCalcValue )` |
| Method | SetCellCalculatedValue(Int32, TableCellCalculatedValueData) | — | `public void SetCellCalculatedValue ( int nCol , TableCellCalculatedValueData pCalcValue )` |
| Method | SetCellCombinedParameters | — | `` |
| Method | SetCellCombinedParameters(Int32, IList<TableCellCombinedParameterData>) | — | `public void SetCellCombinedParameters ( int nCol , IList < TableCellCombinedParameterData > paramData )` |
| Method | SetCellCombinedParameters(Int32, Int32, IList<TableCellCombinedParameterData>) | — | `public void SetCellCombinedParameters ( int nRow , int nCol , IList < TableCellCombinedParameterData > paramData )` |
| Method | SetCellFormatOptions | — | `public void SetCellFormatOptions ( int nRow , int nCol , FormatOptions options )` |
| Method | SetCellParamIdAndCategoryId | — | `` |
| Method | SetCellParamIdAndCategoryId(Int32, ElementId, ElementId) | — | `public void SetCellParamIdAndCategoryId ( int nCol , ElementId paramId , ElementId categoryId )` |
| Method | SetCellParamIdAndCategoryId(Int32, Int32, ElementId, ElementId) | — | `public void SetCellParamIdAndCategoryId ( int nRow , int nCol , ElementId paramId , ElementId categoryId )` |
| Method | SetCellStyle | — | `` |
| Method | SetCellStyle(Int32, Int32, TableCellStyle) | — | `public void SetCellStyle ( int nRow , int nCol , TableCellStyle Style )` |
| Method | SetCellStyle(Int32, TableCellStyle) | — | `public void SetCellStyle ( int nCol , TableCellStyle Style )` |
| Method | SetCellStyle(TableCellStyle) | — | `public void SetCellStyle ( TableCellStyle Style )` |
| Method | SetCellText | — | `public void SetCellText ( int nRow , int nCol , string text )` |
| Method | SetCellType | — | `` |
| Method | SetCellType(Int32, CellType) | — | `public void SetCellType ( int nCol , CellType type )` |
| Method | SetCellType(Int32, Int32, CellType) | — | `public void SetCellType ( int nRow , int nCol , CellType type )` |
| Method | SetColumnWidth | — | `public void SetColumnWidth ( int nCol , double width )` |
| Method | SetColumnWidthInPixels | — | `public void SetColumnWidthInPixels ( int nCol , int width )` |
| Method | SetMergedCell | — | `public void SetMergedCell ( int nRow , int nCol , TableMergedCell mergedCell )` |
| Method | SetRowHeight | — | `public void SetRowHeight ( int nRow , double height )` |
| Method | SetRowHeightInPixels | — | `public void SetRowHeightInPixels ( int nRow , int height )` |
| Property | FirstColumnNumber | — | `public int FirstColumnNumber { get ; }` |
| Property | FirstRowNumber | — | `public int FirstRowNumber { get ; }` |
| Property | HideSection | — | `public bool HideSection { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | LastColumnNumber | — | `public int LastColumnNumber { get ; }` |
| Property | LastRowNumber | — | `public int LastRowNumber { get ; }` |
| Property | NeedsRefresh | — | `public bool NeedsRefresh { get ; set ; }` |
| Property | NumberOfColumns | — | `public int NumberOfColumns { get ; set ; }` |
| Property | NumberOfRows | — | `public int NumberOfRows { get ; set ; }` |