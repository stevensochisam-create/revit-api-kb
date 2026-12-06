---
type: Element
namespace: Autodesk.Revit.DB
version: 2026
members: 92
tags: [revit-api, class]
---

# Element

`Autodesk.Revit.DB.Element` · Revit 2026 · 92 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | ArePhasesModifiable | — | `public bool ArePhasesModifiable ()` |
| Method | CanBeHidden | — | `public bool CanBeHidden ( View pView )` |
| Method | CanBeLocked | — | `public bool CanBeLocked ()` |
| Method | CanDeleteSubelement | — | `public bool CanDeleteSubelement ( Subelement subelem )` |
| Method | CanHaveTypeAssigned | — | `` |
| Method | CanHaveTypeAssigned | — | `public bool CanHaveTypeAssigned ()` |
| Method | CanHaveTypeAssigned(Document, ICollection<ElementId>) | — | `public static bool CanHaveTypeAssigned ( Document document , ICollection < ElementId > elementIds )` |
| Method | ChangeTypeId | — | `` |
| Method | ChangeTypeId(Document, ICollection<ElementId>, ElementId) | — | `public static IDictionary < ElementId , ElementId > ChangeTypeId ( Document document , ICollection < ElementId > elementIds , ElementId typeId )` |
| Method | ChangeTypeId(ElementId) | — | `public ElementId ChangeTypeId ( ElementId typeId )` |
| Method | DeleteEntity | — | `public bool DeleteEntity ( Schema schema )` |
| Method | DeleteSubelement | — | `public bool DeleteSubelement ( Subelement subelem )` |
| Method | DeleteSubelements | — | `public bool DeleteSubelements ( IList < Subelement > subelems )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | EvaluateAllParameterValues | — | `public IList < EvaluatedParameter > EvaluateAllParameterValues ()` |
| Method | EvaluateParameterValues | — | `public IList < EvaluatedParameter > EvaluateParameterValues ( ISet < ElementId > parameterIds )` |
| Method | GetChangeTypeAny | — | `public static ChangeType GetChangeTypeAny ()` |
| Method | GetChangeTypeElementAddition | — | `public static ChangeType GetChangeTypeElementAddition ()` |
| Method | GetChangeTypeElementDeletion | — | `public static ChangeType GetChangeTypeElementDeletion ()` |
| Method | GetChangeTypeGeometry | — | `public static ChangeType GetChangeTypeGeometry ()` |
| Method | GetChangeTypeParameter | — | `` |
| Method | GetChangeTypeParameter(ElementId) | — | `public static ChangeType GetChangeTypeParameter ( ElementId parameterId )` |
| Method | GetChangeTypeParameter(Parameter) | — | `public static ChangeType GetChangeTypeParameter ( Parameter param )` |
| Method | GetDependentElements | — | `public IList < ElementId > GetDependentElements ( ElementFilter filter )` |
| Method | GetEntity | — | `public Entity GetEntity ( Schema schema )` |
| Method | GetEntitySchemaGuids | — | `public IList < Guid > GetEntitySchemaGuids ()` |
| Method | GetExternalFileReference | — | `public ExternalFileReference GetExternalFileReference ()` |
| Method | GetExternalResourceReference | — | `public ExternalResourceReference GetExternalResourceReference ( ExternalResourceType resourceType )` |
| Method | GetExternalResourceReferenceExpanded | — | `public IList < ExternalResourceReference > GetExternalResourceReferenceExpanded ( ExternalResourceType resourceType )` |
| Method | GetExternalResourceReferences | — | `public IDictionary < ExternalResourceType , ExternalResourceReference > GetExternalResourceReferences ()` |
| Method | GetExternalResourceReferencesExpanded | — | `public IDictionary < ExternalResourceType , IList < ExternalResourceReference >> GetExternalResourceReferencesExpanded ()` |
| Method | GetGeneratingElementIds | — | `public ICollection < ElementId > GetGeneratingElementIds ( GeometryObject geometryObject )` |
| Method | GetGeometryObjectFromReference | — | `public GeometryObject GetGeometryObjectFromReference ( Reference reference )` |
| Method | GetMaterialArea | — | `public double GetMaterialArea ( ElementId materialId , bool usePaintMaterial )` |
| Method | GetMaterialIds | — | `public ICollection < ElementId > GetMaterialIds ( bool returnPaintMaterials )` |
| Method | GetMaterialVolume | — | `public double GetMaterialVolume ( ElementId materialId )` |
| Method | GetMonitoredLinkElementIds | — | `public IList < ElementId > GetMonitoredLinkElementIds ()` |
| Method | GetMonitoredLocalElementIds | — | `public IList < ElementId > GetMonitoredLocalElementIds ()` |
| Method | GetOrderedParameters | — | `public IList < Parameter > GetOrderedParameters ()` |
| Method | GetParameter | — | `public Parameter GetParameter ( ForgeTypeId parameterTypeId )` |
| Method | GetParameterFormatOptions | — | `public FormatOptions GetParameterFormatOptions ( ElementId parameterId )` |
| Method | GetParameters | — | `public IList < Parameter > GetParameters ( string name )` |
| Method | GetPhaseStatus | — | `public ElementOnPhaseStatus GetPhaseStatus ( ElementId phaseId )` |
| Method | GetSubelements | — | `public IList < Subelement > GetSubelements ()` |
| Method | GetTypeId | — | `public ElementId GetTypeId ()` |
| Method | GetValidTypes | — | `` |
| Method | GetValidTypes | — | `public ICollection < ElementId > GetValidTypes ()` |
| Method | GetValidTypes(Document, ICollection<ElementId>) | — | `public static ICollection < ElementId > GetValidTypes ( Document document , ICollection < ElementId > elementIds )` |
| Method | HasPhases | — | `public bool HasPhases ()` |
| Method | IsCreatedPhaseOrderValid | — | `public bool IsCreatedPhaseOrderValid ( ElementId createdPhaseId )` |
| Method | IsDemolishedPhaseOrderValid | — | `public bool IsDemolishedPhaseOrderValid ( ElementId demolishedPhaseId )` |
| Method | IsExternalFileReference | — | `public bool IsExternalFileReference ()` |
| Method | IsHidden | — | `public bool IsHidden ( View pView )` |
| Method | IsMonitoringLinkElement | — | `public bool IsMonitoringLinkElement ()` |
| Method | IsMonitoringLocalElement | — | `public bool IsMonitoringLocalElement ()` |
| Method | IsPhaseCreatedValid | — | `public bool IsPhaseCreatedValid ( ElementId createdPhaseId )` |
| Method | IsPhaseDemolishedValid | — | `public bool IsPhaseDemolishedValid ( ElementId demolishedPhaseId )` |
| Method | IsValidType | — | `` |
| Method | IsValidType(Document, ICollection<ElementId>, ElementId) | — | `public static bool IsValidType ( Document document , ICollection < ElementId > elementIds , ElementId typeId )` |
| Method | IsValidType(ElementId) | — | `public bool IsValidType ( ElementId typeId )` |
| Method | LookupParameter | — | `public Parameter LookupParameter ( string name )` |
| Method | RefersToExternalResourceReference | — | `public bool RefersToExternalResourceReference ( ExternalResourceType resourceType )` |
| Method | RefersToExternalResourceReferences | — | `public bool RefersToExternalResourceReferences ()` |
| Method | SetEntity | — | `public void SetEntity ( Entity entity )` |
| Property | AssemblyInstanceId | — | `public ElementId AssemblyInstanceId { get ; }` |
| Property | BoundingBox | — | `public BoundingBoxXYZ this [ View A_0 ] { get ; }` |
| Property | Category | — | `public Category Category { get ; }` |
| Property | CreatedPhaseId | — | `public ElementId CreatedPhaseId { get ; set ; }` |
| Property | DemolishedPhaseId | — | `public ElementId DemolishedPhaseId { get ; set ; }` |
| Property | DesignOption | — | `public DesignOption DesignOption { get ; }` |
| Property | Document | — | `public Document Document { get ; }` |
| Property | Geometry | — | `public GeometryElement this [ Options options ] { get ; }` |
| Property | GroupId | — | `public ElementId GroupId { get ; }` |
| Property | Id | — | `public ElementId Id { get ; }` |
| Property | IsModifiable | — | `public bool IsModifiable { get ; }` |
| Property | IsTransient | — | `public bool IsTransient { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | LevelId | — | `public ElementId LevelId { get ; }` |
| Property | Location | — | `public virtual Location Location { get ; }` |
| Property | Name | — | `public virtual string Name { get ; set ; }` |
| Property | OwnerViewId | — | `public ElementId OwnerViewId { get ; }` |
| Property | Parameter | — | `` |
| Property | Parameter(BuiltInParameter) | — | `public Parameter this [ BuiltInParameter parameterId ] { get ; }` |
| Property | Parameter(Definition) | — | `public Parameter this [ Definition definition ] { get ; }` |
| Property | Parameter(Guid) | — | `public Parameter this [ Guid guid ] { get ; }` |
| Property | Parameters | — | `public ParameterSet Parameters { get ; }` |
| Property | ParametersMap | — | `public ParameterMap ParametersMap { get ; }` |
| Property | Pinned | — | `public bool Pinned { get ; set ; }` |
| Property | UniqueId | — | `public string UniqueId { get ; }` |
| Property | VersionGuid | — | `public Guid VersionGuid { get ; }` |
| Property | ViewSpecific | — | `public bool ViewSpecific { get ; }` |
| Property | WorksetId | — | `public WorksetId WorksetId { get ; }` |