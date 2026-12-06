---
type: ViewSchedule
namespace: Autodesk.Revit.DB
version: 2026
members: 67
tags: [revit-api, class]
---

# ViewSchedule

`Autodesk.Revit.DB.ViewSchedule` · Revit 2026 · 67 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanGroupHeaders | — | `public bool CanGroupHeaders ( int top , int left , int bottom , int right )` |
| Method | CanUngroupHeaders | — | `public bool CanUngroupHeaders ( int top , int left , int bottom , int right )` |
| Method | CreateKeySchedule | — | `public static ViewSchedule CreateKeySchedule ( Document document , ElementId categoryId )` |
| Method | CreateKeynoteLegend | — | `public static ViewSchedule CreateKeynoteLegend ( Document document )` |
| Method | CreateMaterialTakeoff | — | `public static ViewSchedule CreateMaterialTakeoff ( Document document , ElementId categoryId )` |
| Method | CreateNoteBlock | — | `public static ViewSchedule CreateNoteBlock ( Document document , ElementId familyId )` |
| Method | CreateRevisionSchedule | — | `public static ViewSchedule CreateRevisionSchedule ( Document document )` |
| Method | CreateSchedule | — | `` |
| Method | CreateSchedule(Document, ElementId) | — | `public static ViewSchedule CreateSchedule ( Document document , ElementId categoryId )` |
| Method | CreateSchedule(Document, ElementId, ElementId) | — | `public static ViewSchedule CreateSchedule ( Document document , ElementId categoryId , ElementId areaSchemeId )` |
| Method | CreateSheetList | — | `public static ViewSchedule CreateSheetList ( Document document )` |
| Method | CreateViewList | — | `public static ViewSchedule CreateViewList ( Document document )` |
| Method | DeleteSegment | — | `public void DeleteSegment ( int segmentIndex )` |
| Method | Export | — | `public void Export ( string folder , string name , ViewScheduleExportOptions options )` |
| Method | GetDefaultNameForKeySchedule | — | `public static string GetDefaultNameForKeySchedule ( Document document , ElementId categoryId )` |
| Method | GetDefaultNameForKeynoteLegend | — | `public static string GetDefaultNameForKeynoteLegend ( Document document )` |
| Method | GetDefaultNameForMaterialTakeoff | — | `public static string GetDefaultNameForMaterialTakeoff ( Document document , ElementId categoryId )` |
| Method | GetDefaultNameForNoteBlock | — | `public static string GetDefaultNameForNoteBlock ( Document document )` |
| Method | GetDefaultNameForRevisionSchedule | — | `public static string GetDefaultNameForRevisionSchedule ( Document document )` |
| Method | GetDefaultNameForSchedule | — | `` |
| Method | GetDefaultNameForSchedule(Document, ElementId) | — | `public static string GetDefaultNameForSchedule ( Document document , ElementId categoryId )` |
| Method | GetDefaultNameForSchedule(Document, ElementId, ElementId) | — | `public static string GetDefaultNameForSchedule ( Document document , ElementId categoryId , ElementId areaSchemeId )` |
| Method | GetDefaultNameForSheetList | — | `public static string GetDefaultNameForSheetList ( Document document )` |
| Method | GetDefaultNameForViewList | — | `public static string GetDefaultNameForViewList ( Document document )` |
| Method | GetDefaultParameterNameForKeySchedule | — | `public static string GetDefaultParameterNameForKeySchedule ( Document document , ElementId categoryId )` |
| Method | GetScheduleHeightsOnSheet | — | `public ScheduleHeightsOnSheet GetScheduleHeightsOnSheet ()` |
| Method | GetScheduleInstances | — | `public IList < ElementId > GetScheduleInstances ( int segmentIndex )` |
| Method | GetSegmentCount | — | `public int GetSegmentCount ()` |
| Method | GetSegmentHeight | — | `public double GetSegmentHeight ( int segmentIndex )` |
| Method | GetStripedRowsColor | — | `public Color GetStripedRowsColor ( StripedRowPattern index )` |
| Method | GetTableData | — | `public TableData GetTableData ()` |
| Method | GetValidCategoriesForKeySchedule | — | `public static ICollection < ElementId > GetValidCategoriesForKeySchedule ()` |
| Method | GetValidCategoriesForMaterialTakeoff | — | `public static ICollection < ElementId > GetValidCategoriesForMaterialTakeoff ()` |
| Method | GetValidCategoriesForSchedule | — | `public static ICollection < ElementId > GetValidCategoriesForSchedule ()` |
| Method | GetValidFamiliesForNoteBlock | — | `public static ICollection < ElementId > GetValidFamiliesForNoteBlock ( Document document )` |
| Method | GroupHeaders | — | `public void GroupHeaders ( int top , int left , int bottom , int right , string caption )` |
| Method | HasImageField | — | `public bool HasImageField ()` |
| Method | IsDataOutOfDate | — | `public bool IsDataOutOfDate ()` |
| Method | IsSplit | — | `public bool IsSplit ()` |
| Method | IsValidCategoryForKeySchedule | — | `public static bool IsValidCategoryForKeySchedule ( ElementId categoryId )` |
| Method | IsValidCategoryForMaterialTakeoff | — | `public static bool IsValidCategoryForMaterialTakeoff ( ElementId categoryId )` |
| Method | IsValidCategoryForSchedule | — | `public static bool IsValidCategoryForSchedule ( ElementId categoryId )` |
| Method | IsValidFamilyForNoteBlock | — | `public static bool IsValidFamilyForNoteBlock ( Document document , ElementId familyId )` |
| Method | IsValidTextTypeId | — | `public bool IsValidTextTypeId ( ElementId textTypeId )` |
| Method | MergeSegments | — | `public void MergeSegments ( int movedSegmentIndex , int targetSegmentIndex )` |
| Method | RefreshData | — | `public bool RefreshData ()` |
| Method | RestoreImageSize | — | `public void RestoreImageSize ()` |
| Method | SetSegmentHeight | — | `public void SetSegmentHeight ( int segmentIndex , double height )` |
| Method | SetStripedRowsColor | — | `public void SetStripedRowsColor ( StripedRowPattern index , Color color )` |
| Method | Split | — | `` |
| Method | Split(IList<Double>) | — | `public void Split ( IList < double > segmentHeights )` |
| Method | Split(Int32) | — | `public void Split ( int segmentNumber )` |
| Method | SplitSegment | — | `public void SplitSegment ( int segmentIndex , IList < double > segmentHeights )` |
| Method | UngroupHeaders | — | `public void UngroupHeaders ( int top , int left , int bottom , int right )` |
| Property | BodyTextTypeId | — | `public ElementId BodyTextTypeId { get ; set ; }` |
| Property | Definition | — | `public ScheduleDefinition Definition { get ; }` |
| Property | EmbeddedDefinition | — | `public ScheduleDefinition EmbeddedDefinition { get ; }` |
| Property | HasStripedRows | — | `public bool HasStripedRows { get ; set ; }` |
| Property | HeaderTextTypeId | — | `public ElementId HeaderTextTypeId { get ; set ; }` |
| Property | IsHeaderFrozen | — | `public static bool IsHeaderFrozen { get ; set ; }` |
| Property | IsInternalKeynoteSchedule | — | `public bool IsInternalKeynoteSchedule { get ; }` |
| Property | IsTitleblockRevisionSchedule | — | `public bool IsTitleblockRevisionSchedule { get ; }` |
| Property | KeyScheduleParameterName | — | `public string KeyScheduleParameterName { get ; set ; }` |
| Property | RowHeight | — | `public double RowHeight { get ; set ; }` |
| Property | RowHeightOverride | — | `public RowHeightOverrideOptions RowHeightOverride { get ; set ; }` |
| Property | TitleTextTypeId | — | `public ElementId TitleTextTypeId { get ; set ; }` |
| Property | UseStripedRowsOnSheets | — | `public bool UseStripedRowsOnSheets { get ; set ; }` |