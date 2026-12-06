---
type: View
namespace: Autodesk.Revit.DB
version: 2026
members: 142
tags: [revit-api, class]
---

# View

`Autodesk.Revit.DB.View` · Revit 2026 · 142 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddFilter | — | `public void AddFilter ( ElementId filterElementId )` |
| Method | AllowsAnalysisDisplay | — | `public bool AllowsAnalysisDisplay ()` |
| Method | ApplyViewTemplateParameters | — | `public void ApplyViewTemplateParameters ( View otherView )` |
| Method | AreGraphicsOverridesAllowed | — | `public bool AreGraphicsOverridesAllowed ()` |
| Method | CanApplyColorFillScheme | — | `public bool CanApplyColorFillScheme ( ElementId categoryId , ElementId schemeId )` |
| Method | CanCategoryBeHidden | — | `public bool CanCategoryBeHidden ( ElementId elementId )` |
| Method | CanCategoryBeHiddenTemporary | — | `public bool CanCategoryBeHiddenTemporary ( ElementId elementId )` |
| Method | CanEnableTemporaryViewPropertiesMode | — | `public bool CanEnableTemporaryViewPropertiesMode ()` |
| Method | CanModifyDetailLevel | — | `public bool CanModifyDetailLevel ()` |
| Method | CanModifyDisplayStyle | — | `public bool CanModifyDisplayStyle ()` |
| Method | CanModifyViewDiscipline | — | `public bool CanModifyViewDiscipline ()` |
| Method | CanUseDepthCueing | — | `public bool CanUseDepthCueing ()` |
| Method | CanUseTemporaryVisibilityModes | — | `public bool CanUseTemporaryVisibilityModes ()` |
| Method | CanViewBeDuplicated | — | `public bool CanViewBeDuplicated ( ViewDuplicateOption duplicateOption )` |
| Method | ConvertTemporaryHideIsolateToPermanent | — | `public void ConvertTemporaryHideIsolateToPermanent ()` |
| Method | ConvertToIndependent | — | `public void ConvertToIndependent ()` |
| Method | CreateViewTemplate | — | `public View CreateViewTemplate ()` |
| Method | DisableTemporaryViewMode | — | `public void DisableTemporaryViewMode ( TemporaryViewMode mode )` |
| Method | Duplicate | — | `public ElementId Duplicate ( ViewDuplicateOption duplicateOption )` |
| Method | EnableRevealHiddenMode | — | `public void EnableRevealHiddenMode ()` |
| Method | EnableTemporaryViewPropertiesMode | — | `public bool EnableTemporaryViewPropertiesMode ( ElementId viewTemplateId )` |
| Method | GetBackground | — | `public ViewDisplayBackground GetBackground ()` |
| Method | GetCalloutParentId | — | `public ElementId GetCalloutParentId ()` |
| Method | GetCategoryHidden | — | `public bool GetCategoryHidden ( ElementId categoryId )` |
| Method | GetCategoryOverrides | — | `public OverrideGraphicSettings GetCategoryOverrides ( ElementId categoryId )` |
| Method | GetColorFillSchemeId | — | `public ElementId GetColorFillSchemeId ( ElementId categoryId )` |
| Method | GetCropRegionShapeManager | — | `public ViewCropRegionShapeManager GetCropRegionShapeManager ()` |
| Method | GetCropRegionShapeManagerForReferenceCallout | — | `public static ViewCropRegionShapeManager GetCropRegionShapeManagerForReferenceCallout ( Document doc , ElementId callout )` |
| Method | GetDependentViewIds | — | `public ICollection < ElementId > GetDependentViewIds ()` |
| Method | GetDepthCueing | — | `public ViewDisplayDepthCueing GetDepthCueing ()` |
| Method | GetDirectContext3DHandleOverrides | — | `public DirectContext3DHandleOverrides GetDirectContext3DHandleOverrides ()` |
| Method | GetElementOverrides | — | `public OverrideGraphicSettings GetElementOverrides ( ElementId elementId )` |
| Method | GetFilterOverrides | — | `public OverrideGraphicSettings GetFilterOverrides ( ElementId filterElementId )` |
| Method | GetFilterVisibility | — | `public bool GetFilterVisibility ( ElementId filterElementId )` |
| Method | GetFilters | — | `public ICollection < ElementId > GetFilters ()` |
| Method | GetIsFilterEnabled | — | `public bool GetIsFilterEnabled ( ElementId filterElementId )` |
| Method | GetLinkOverrides | — | `public RevitLinkGraphicsSettings GetLinkOverrides ( ElementId linkId )` |
| Method | GetModelToProjectionTransforms | — | `public IList < TransformWithBoundary > GetModelToProjectionTransforms ()` |
| Method | GetNonControlledTemplateParameterIds | — | `public ICollection < ElementId > GetNonControlledTemplateParameterIds ()` |
| Method | GetOrderedFilters | — | `public IList < ElementId > GetOrderedFilters ()` |
| Method | GetPlacementOnSheetStatus | — | `public ViewPlacementOnSheetStatus GetPlacementOnSheetStatus ()` |
| Method | GetPointCloudOverrides | — | `public PointCloudOverrides GetPointCloudOverrides ()` |
| Method | GetPrimaryViewId | — | `public ElementId GetPrimaryViewId ()` |
| Method | GetReferenceCallouts | — | `public ICollection < ElementId > GetReferenceCallouts ()` |
| Method | GetReferenceElevations | — | `public ICollection < ElementId > GetReferenceElevations ()` |
| Method | GetReferenceSections | — | `public ICollection < ElementId > GetReferenceSections ()` |
| Method | GetSketchyLines | — | `public ViewDisplaySketchyLines GetSketchyLines ()` |
| Method | GetTemplateParameterIds | — | `public IList < ElementId > GetTemplateParameterIds ()` |
| Method | GetTemporaryViewPropertiesId | — | `public ElementId GetTemporaryViewPropertiesId ()` |
| Method | GetTemporaryViewPropertiesName | — | `public string GetTemporaryViewPropertiesName ()` |
| Method | GetViewDisplayModel | — | `public ViewDisplayModel GetViewDisplayModel ()` |
| Method | GetWorksetVisibility | — | `public WorksetVisibility GetWorksetVisibility ( WorksetId worksetId )` |
| Method | GetWorksharingDisplayMode | — | `public WorksharingDisplayMode GetWorksharingDisplayMode ()` |
| Method | HasDetailLevel | — | `public bool HasDetailLevel ()` |
| Method | HasDisplayStyle | — | `public bool HasDisplayStyle ()` |
| Method | HasViewDiscipline | — | `public bool HasViewDiscipline ()` |
| Method | HasViewTransforms | — | `public bool HasViewTransforms ()` |
| Method | HideActiveWorkPlane | — | `public void HideActiveWorkPlane ()` |
| Method | HideCategoriesTemporary | — | `public void HideCategoriesTemporary ( ICollection < ElementId > elementIds )` |
| Method | HideCategoryTemporary | — | `public void HideCategoryTemporary ( ElementId elementId )` |
| Method | HideElementTemporary | — | `public void HideElementTemporary ( ElementId elementId )` |
| Method | HideElements | — | `public void HideElements ( ICollection < ElementId > elementIdSet )` |
| Method | HideElementsTemporary | — | `public void HideElementsTemporary ( ICollection < ElementId > elementIdSet )` |
| Method | IsCategoryOverridable | — | `public bool IsCategoryOverridable ( ElementId categoryId )` |
| Method | IsElementVisibleInTemporaryViewMode | — | `public bool IsElementVisibleInTemporaryViewMode ( TemporaryViewMode mode , ElementId id )` |
| Method | IsFilterApplied | — | `public bool IsFilterApplied ( ElementId filterElementId )` |
| Method | IsInTemporaryViewMode | — | `public bool IsInTemporaryViewMode ( TemporaryViewMode mode )` |
| Method | IsTemporaryHideIsolateActive | — | `public bool IsTemporaryHideIsolateActive ()` |
| Method | IsTemporaryViewPropertiesModeEnabled | — | `public bool IsTemporaryViewPropertiesModeEnabled ()` |
| Method | IsValidViewScale | — | `public static bool IsValidViewScale ( int viewScale )` |
| Method | IsValidViewTemplate | — | `public bool IsValidViewTemplate ( ElementId templateId )` |
| Method | IsViewValidForTemplateCreation | — | `public bool IsViewValidForTemplateCreation ()` |
| Method | IsWorksetVisible | — | `public bool IsWorksetVisible ( WorksetId worksetId )` |
| Method | IsolateCategoriesTemporary | — | `public void IsolateCategoriesTemporary ( ICollection < ElementId > elementIds )` |
| Method | IsolateCategoryTemporary | — | `public void IsolateCategoryTemporary ( ElementId elementId )` |
| Method | IsolateElementTemporary | — | `public void IsolateElementTemporary ( ElementId elementId )` |
| Method | IsolateElementsTemporary | — | `public void IsolateElementsTemporary ( ICollection < ElementId > elementIds )` |
| Method | Print | — | `` |
| Method | Print | — | `public void Print ()` |
| Method | Print(Boolean) | — | `public void Print ( bool useCurrentPrintSettings )` |
| Method | Print(View) | — | `public void Print ( View viewTemplate )` |
| Method | Print(View, Boolean) | — | `public void Print ( View viewTemplate , bool useCurrentPrintSettings )` |
| Method | RemoveCalloutParent | — | `public void RemoveCalloutParent ()` |
| Method | RemoveFilter | — | `public void RemoveFilter ( ElementId filterElementId )` |
| Method | RemoveLinkOverrides | — | `public void RemoveLinkOverrides ( ElementId linkId )` |
| Method | RestoreCalloutParent | — | `public void RestoreCalloutParent ()` |
| Method | SetBackground | — | `public void SetBackground ( ViewDisplayBackground background )` |
| Method | SetCategoryHidden | — | `public void SetCategoryHidden ( ElementId categoryId , bool hide )` |
| Method | SetCategoryOverrides | — | `public void SetCategoryOverrides ( ElementId categoryId , OverrideGraphicSettings overrideGraphicSettings )` |
| Method | SetColorFillSchemeId | — | `public void SetColorFillSchemeId ( ElementId categoryId , ElementId schemeId )` |
| Method | SetDepthCueing | — | `public void SetDepthCueing ( ViewDisplayDepthCueing depthCueing )` |
| Method | SetElementOverrides | — | `public void SetElementOverrides ( ElementId elementId , OverrideGraphicSettings overrideGraphicSettings )` |
| Method | SetFilterOverrides | — | `public void SetFilterOverrides ( ElementId filterElementId , OverrideGraphicSettings overrideGraphicSettings )` |
| Method | SetFilterVisibility | — | `public void SetFilterVisibility ( ElementId filterElementId , bool visibility )` |
| Method | SetIsFilterEnabled | — | `public void SetIsFilterEnabled ( ElementId filterElementId , bool enable )` |
| Method | SetLinkOverrides | — | `public void SetLinkOverrides ( ElementId linkId , RevitLinkGraphicsSettings linkDisplaySettings )` |
| Method | SetNonControlledTemplateParameterIds | — | `public void SetNonControlledTemplateParameterIds ( ICollection < ElementId > newSet )` |
| Method | SetSketchyLines | — | `public void SetSketchyLines ( ViewDisplaySketchyLines sketchyLines )` |
| Method | SetViewDisplayModel | — | `public void SetViewDisplayModel ( ViewDisplayModel viewDisplayModel )` |
| Method | SetWorksetVisibility | — | `public void SetWorksetVisibility ( WorksetId worksetId , WorksetVisibility visible )` |
| Method | SetWorksharingDisplayMode | — | `public void SetWorksharingDisplayMode ( WorksharingDisplayMode displayMode )` |
| Method | ShowActiveWorkPlane | — | `public void ShowActiveWorkPlane ()` |
| Method | SupportedColorFillCategoryIds | — | `public ICollection < ElementId > SupportedColorFillCategoryIds ()` |
| Method | SupportsRevealConstraints | — | `public bool SupportsRevealConstraints ()` |
| Method | SupportsWorksharingDisplayMode | — | `public bool SupportsWorksharingDisplayMode ( WorksharingDisplayMode mode )` |
| Method | UnhideElements | — | `public void UnhideElements ( ICollection < ElementId > elementIdSet )` |
| Property | AnalysisDisplayStyleId | — | `public ElementId AnalysisDisplayStyleId { get ; set ; }` |
| Property | AreAnalyticalModelCategoriesHidden | — | `public bool AreAnalyticalModelCategoriesHidden { get ; set ; }` |
| Property | AreAnnotationCategoriesHidden | — | `public bool AreAnnotationCategoriesHidden { get ; set ; }` |
| Property | AreCoordinationModelHandlesHidden | — | `public bool AreCoordinationModelHandlesHidden { get ; set ; }` |
| Property | AreImportCategoriesHidden | — | `public bool AreImportCategoriesHidden { get ; set ; }` |
| Property | AreModelCategoriesHidden | — | `public bool AreModelCategoriesHidden { get ; set ; }` |
| Property | ArePointCloudsHidden | — | `public bool ArePointCloudsHidden { get ; set ; }` |
| Property | AssociatedAssemblyInstanceId | — | `public ElementId AssociatedAssemblyInstanceId { get ; }` |
| Property | CanBePrinted | — | `public bool CanBePrinted { get ; }` |
| Property | CropBox | — | `public BoundingBoxXYZ CropBox { get ; set ; }` |
| Property | CropBoxActive | — | `public bool CropBoxActive { get ; set ; }` |
| Property | CropBoxVisible | — | `public bool CropBoxVisible { get ; set ; }` |
| Property | DetailLevel | — | `public ViewDetailLevel DetailLevel { get ; set ; }` |
| Property | Discipline | — | `public ViewDiscipline Discipline { get ; set ; }` |
| Property | DisplayStyle | — | `public DisplayStyle DisplayStyle { get ; set ; }` |
| Property | GenLevel | — | `public Level GenLevel { get ; }` |
| Property | IsAssemblyView | — | `public bool IsAssemblyView { get ; }` |
| Property | IsCallout | — | `public bool IsCallout { get ; }` |
| Property | IsTemplate | — | `public bool IsTemplate { get ; }` |
| Property | Origin | — | `public XYZ Origin { get ; }` |
| Property | Outline | — | `public BoundingBoxUV Outline { get ; }` |
| Property | PartsVisibility | — | `public PartsVisibility PartsVisibility { get ; set ; }` |
| Property | RevealConstraintsMode | — | `public bool RevealConstraintsMode { get ; set ; }` |
| Property | RightDirection | — | `public XYZ RightDirection { get ; }` |
| Property | Scale | — | `public int Scale { get ; set ; }` |
| Property | ShadowIntensity | — | `public int ShadowIntensity { get ; set ; }` |
| Property | SketchPlane | — | `public SketchPlane SketchPlane { get ; set ; }` |
| Property | SunAndShadowSettings | — | `public SunAndShadowSettings SunAndShadowSettings { get ; }` |
| Property | SunlightIntensity | — | `public int SunlightIntensity { get ; set ; }` |
| Property | TemporaryViewModes | — | `public TemporaryViewModes TemporaryViewModes { get ; }` |
| Property | Title | — | `public string Title { get ; }` |
| Property | UpDirection | — | `public XYZ UpDirection { get ; }` |
| Property | ViewDirection | — | `public XYZ ViewDirection { get ; }` |
| Property | ViewPositionId | — | `public ElementId ViewPositionId { get ; set ; }` |
| Property | ViewTemplateId | — | `public ElementId ViewTemplateId { get ; set ; }` |
| Property | ViewType | — | `public ViewType ViewType { get ; }` |