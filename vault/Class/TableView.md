---
type: TableView
namespace: Autodesk.Revit.DB
version: 2026
members: 12
tags: [revit-api, class]
---

# TableView

`Autodesk.Revit.DB.TableView` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | GetAvailableParameterCategories | — | `public IList < ElementId > GetAvailableParameterCategories ( SectionType sectionType , int row )` |
| Method | GetAvailableParameters | — | `public static IList < ElementId > GetAvailableParameters ( Document cda , ElementId categoryId )` |
| Method | GetCalculatedValueName | — | `public string GetCalculatedValueName ( SectionType sectionType , int row , int column )` |
| Method | GetCalculatedValueText | — | `public string GetCalculatedValueText ( SectionType sectionType , int row , int column )` |
| Method | GetCellText | — | `public string GetCellText ( SectionType sectionType , int row , int column )` |
| Method | IsValidSectionType | — | `public bool IsValidSectionType ( SectionType sectionType )` |
| Property | MaximumColumnWidth | — | `public int MaximumColumnWidth { get ; }` |
| Property | MaximumGridWidth | — | `public int MaximumGridWidth { get ; }` |
| Property | MaximumRowHeight | — | `public int MaximumRowHeight { get ; }` |
| Property | MinimumColumnWidth | — | `public int MinimumColumnWidth { get ; }` |
| Property | MinimumRowHeight | — | `public int MinimumRowHeight { get ; }` |
| Property | TargetId | — | `public ElementId TargetId { get ; set ; }` |