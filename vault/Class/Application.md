---
type: Application
namespace: Autodesk.Revit.Creation
version: 2026
members: 184
tags: [revit-api, class]
---

# Application

`Autodesk.Revit.Creation.Application` · Revit 2026 · 184 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Event | ApplicationInitialized | — | `public event EventHandler < ApplicationInitializedEventArgs > ApplicationInitialized` |
| Event | DocumentChanged | — | `public event EventHandler < DocumentChangedEventArgs > DocumentChanged` |
| Event | DocumentClosed | — | `public event EventHandler < DocumentClosedEventArgs > DocumentClosed` |
| Event | DocumentClosing | — | `public event EventHandler < DocumentClosingEventArgs > DocumentClosing` |
| Event | DocumentCreated | — | `public event EventHandler < DocumentCreatedEventArgs > DocumentCreated` |
| Event | DocumentCreating | — | `public event EventHandler < DocumentCreatingEventArgs > DocumentCreating` |
| Event | DocumentOpened | — | `public event EventHandler < DocumentOpenedEventArgs > DocumentOpened` |
| Event | DocumentOpening | — | `public event EventHandler < DocumentOpeningEventArgs > DocumentOpening` |
| Event | DocumentPrinted | — | `public event EventHandler < DocumentPrintedEventArgs > DocumentPrinted` |
| Event | DocumentPrinting | — | `public event EventHandler < DocumentPrintingEventArgs > DocumentPrinting` |
| Event | DocumentReloadedLatest | — | `public event EventHandler < DocumentReloadedLatestEventArgs > DocumentReloadedLatest` |
| Event | DocumentReloadingLatest | — | `public event EventHandler < DocumentReloadingLatestEventArgs > DocumentReloadingLatest` |
| Event | DocumentSaved | — | `public event EventHandler < DocumentSavedEventArgs > DocumentSaved` |
| Event | DocumentSavedAs | — | `public event EventHandler < DocumentSavedAsEventArgs > DocumentSavedAs` |
| Event | DocumentSaving | — | `public event EventHandler < DocumentSavingEventArgs > DocumentSaving` |
| Event | DocumentSavingAs | — | `public event EventHandler < DocumentSavingAsEventArgs > DocumentSavingAs` |
| Event | DocumentSynchronizedWithCentral | — | `public event EventHandler < DocumentSynchronizedWithCentralEventArgs > DocumentSynchronizedWithCentral` |
| Event | DocumentSynchronizingWithCentral | — | `public event EventHandler < DocumentSynchronizingWithCentralEventArgs > DocumentSynchronizingWithCentral` |
| Event | DocumentWorksharingEnabled | — | `public event EventHandler < DocumentWorksharingEnabledEventArgs > DocumentWorksharingEnabled` |
| Event | ElementTypeDuplicated | — | `public event EventHandler < ElementTypeDuplicatedEventArgs > ElementTypeDuplicated` |
| Event | ElementTypeDuplicating | — | `public event EventHandler < ElementTypeDuplicatingEventArgs > ElementTypeDuplicating` |
| Event | FailuresProcessing | — | `public event EventHandler < FailuresProcessingEventArgs > FailuresProcessing` |
| Event | FamilyLoadedIntoDocument | — | `public event EventHandler < FamilyLoadedIntoDocumentEventArgs > FamilyLoadedIntoDocument` |
| Event | FamilyLoadingIntoDocument | — | `public event EventHandler < FamilyLoadingIntoDocumentEventArgs > FamilyLoadingIntoDocument` |
| Event | FileExported | — | `public event EventHandler < FileExportedEventArgs > FileExported` |
| Event | FileExporting | — | `public event EventHandler < FileExportingEventArgs > FileExporting` |
| Event | FileImported | — | `public event EventHandler < FileImportedEventArgs > FileImported` |
| Event | FileImporting | — | `public event EventHandler < FileImportingEventArgs > FileImporting` |
| Event | LinkedResourceOpened | — | `public event EventHandler < LinkedResourceOpenedEventArgs > LinkedResourceOpened` |
| Event | LinkedResourceOpening | — | `public event EventHandler < LinkedResourceOpeningEventArgs > LinkedResourceOpening` |
| Event | ProgressChanged | — | `public event EventHandler < ProgressChangedEventArgs > ProgressChanged` |
| Event | ViewExported | — | `public event EventHandler < ViewExportedEventArgs > ViewExported` |
| Event | ViewExporting | — | `public event EventHandler < ViewExportingEventArgs > ViewExporting` |
| Event | ViewPrinted | — | `public event EventHandler < ViewPrintedEventArgs > ViewPrinted` |
| Event | ViewPrinting | — | `public event EventHandler < ViewPrintingEventArgs > ViewPrinting` |
| Event | ViewsExportedByContext | — | `public event EventHandler < ViewsExportedByContextEventArgs > ViewsExportedByContext` |
| Event | ViewsExportingByContext | — | `public event EventHandler < ViewsExportingByContextEventArgs > ViewsExportingByContext` |
| Event | WorksharedOperationProgressChanged | — | `public event EventHandler < WorksharedOperationProgressChangedEventArgs > WorksharedOperationProgressChanged` |
| Method | CopyModel | — | `public void CopyModel ( ModelPath sourceModelPath , string destFilePath , bool overwrite )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | ExtractPartAtomFromFamilyFile | — | `public void ExtractPartAtomFromFamilyFile ( string familyFilePath , string xmlFilePath )` |
| Method | GetAssets | — | `public IList < Asset > GetAssets ( AssetType assetType )` |
| Method | GetFailureDefinitionRegistry | — | `public static FailureDefinitionRegistry GetFailureDefinitionRegistry ()` |
| Method | GetLibraryPaths | — | `public IDictionary < string , string > GetLibraryPaths ()` |
| Method | GetRevitServerNetworkHosts | — | `public IList < string > GetRevitServerNetworkHosts ()` |
| Method | GetSystemsAnalysisWorkflowNames | — | `public IList < string > GetSystemsAnalysisWorkflowNames ()` |
| Method | GetSystemsAnalysisWorkflows | — | `public IDictionary < string , string > GetSystemsAnalysisWorkflows ()` |
| Method | GetWorksharingCentralGUID | — | `public Guid GetWorksharingCentralGUID ( ServerPath serverModelPath )` |
| Method | IsJournalPlaying | — | `public bool IsJournalPlaying ()` |
| Method | IsValidThickness | — | `public static bool IsValidThickness ( double thickness )` |
| Method | NewAreaCreationData | — | `public AreaCreationData NewAreaCreationData ( ViewPlan areaView , UV point )` |
| Method | NewBoundingBoxUV | — | `` |
| Method | NewBoundingBoxUV | — | `public BoundingBoxUV NewBoundingBoxUV ()` |
| Method | NewBoundingBoxUV(Double, Double, Double, Double) | — | `public BoundingBoxUV NewBoundingBoxUV ( double min_u , double min_v , double max_u , double max_v )` |
| Method | NewBoundingBoxXYZ | — | `public BoundingBoxXYZ NewBoundingBoxXYZ ()` |
| Method | NewCategorySet | — | `public CategorySet NewCategorySet ()` |
| Method | NewColor | — | `public Color NewColor ()` |
| Method | NewCombinableElementArray | — | `public CombinableElementArray NewCombinableElementArray ()` |
| Method | NewCurveArrArray | — | `public CurveArrArray NewCurveArrArray ()` |
| Method | NewCurveArray | — | `public CurveArray NewCurveArray ()` |
| Method | NewCurveLoopsProfile | — | `public CurveLoopsProfile NewCurveLoopsProfile ( CurveArrArray curveLoops )` |
| Method | NewDWFExportOptions | — | `public DWFExportOptions NewDWFExportOptions ()` |
| Method | NewDWFXExportOptions | — | `public DWFXExportOptions NewDWFXExportOptions ()` |
| Method | NewDoubleArray | — | `public DoubleArray NewDoubleArray ()` |
| Method | NewElementId | — | `public ElementId NewElementId ()` |
| Method | NewElementSet | — | `public ElementSet NewElementSet ()` |
| Method | NewFBXExportOptions | — | `public FBXExportOptions NewFBXExportOptions ()` |
| Method | NewFaceArray | — | `public FaceArray NewFaceArray ()` |
| Method | NewFamilyDocument | — | `public virtual Document NewFamilyDocument ( string templateFileName )` |
| Method | NewFamilyInstanceCreationData | — | `` |
| Method | NewFamilyInstanceCreationData(Curve, FamilySymbol, Level, StructuralType) | — | `public FamilyInstanceCreationData NewFamilyInstanceCreationData ( Curve curve , FamilySymbol symbol , Level level , StructuralType structuralType )` |
| Method | NewFamilyInstanceCreationData(Face, Line, FamilySymbol) | — | `public FamilyInstanceCreationData NewFamilyInstanceCreationData ( Face face , Line position , FamilySymbol symbol )` |
| Method | NewFamilyInstanceCreationData(Face, XYZ, XYZ, FamilySymbol) | — | `public FamilyInstanceCreationData NewFamilyInstanceCreationData ( Face face , XYZ location , XYZ referenceDirection , FamilySymbol symbol )` |
| Method | NewFamilyInstanceCreationData(FamilySymbol, IList<XYZ>) | — | `public FamilyInstanceCreationData NewFamilyInstanceCreationData ( FamilySymbol symbol , IList < XYZ > adaptivePoints )` |
| Method | NewFamilyInstanceCreationData(XYZ, FamilySymbol, Element, Level, StructuralType) | — | `public FamilyInstanceCreationData NewFamilyInstanceCreationData ( XYZ location , FamilySymbol symbol , Element host , Level level , StructuralType structuralType )` |
| Method | NewFamilyInstanceCreationData(XYZ, FamilySymbol, Element, StructuralType) | — | `public FamilyInstanceCreationData NewFamilyInstanceCreationData ( XYZ location , FamilySymbol symbol , Element host , StructuralType structuralType )` |
| Method | NewFamilyInstanceCreationData(XYZ, FamilySymbol, Level, StructuralType) | — | `public FamilyInstanceCreationData NewFamilyInstanceCreationData ( XYZ location , FamilySymbol symbol , Level level , StructuralType structuralType )` |
| Method | NewFamilyInstanceCreationData(XYZ, FamilySymbol, StructuralType) | — | `public FamilyInstanceCreationData NewFamilyInstanceCreationData ( XYZ location , FamilySymbol symbol , StructuralType structuralType )` |
| Method | NewFamilyInstanceCreationData(XYZ, FamilySymbol, XYZ, Element, StructuralType) | — | `public FamilyInstanceCreationData NewFamilyInstanceCreationData ( XYZ location , FamilySymbol symbol , XYZ referenceDirection , Element host , StructuralType structuralType )` |
| Method | NewFamilySymbolProfile | — | `public FamilySymbolProfile NewFamilySymbolProfile ( FamilySymbol familySymbol )` |
| Method | NewGBXMLImportOptions | — | `public GBXMLImportOptions NewGBXMLImportOptions ()` |
| Method | NewGeometryOptions | — | `public Options NewGeometryOptions ()` |
| Method | NewInstanceBinding | — | `` |
| Method | NewInstanceBinding | — | `public InstanceBinding NewInstanceBinding ()` |
| Method | NewInstanceBinding(CategorySet) | — | `public InstanceBinding NewInstanceBinding ( CategorySet categorySet )` |
| Method | NewIntersectionResultArray | — | `public IntersectionResultArray NewIntersectionResultArray ()` |
| Method | NewPointOnEdge | — | `public PointOnEdge NewPointOnEdge ( Reference edgeReference , PointLocationOnCurve locationOnCurve )` |
| Method | NewPointOnEdgeEdgeIntersection | — | `public PointOnEdgeEdgeIntersection NewPointOnEdgeEdgeIntersection ( Reference edgeReference1 , Reference edgeReference2 )` |
| Method | NewPointOnEdgeFaceIntersection | — | `public PointOnEdgeFaceIntersection NewPointOnEdgeFaceIntersection ( Reference edgeReference , Reference faceReference , bool orientWithEdge )` |
| Method | NewPointOnFace | — | `public PointOnFace NewPointOnFace ( Reference faceReference , UV uv )` |
| Method | NewPointOnPlane | — | `public PointOnPlane NewPointOnPlane ( Reference planeReference , UV position , UV xvec , double offset )` |
| Method | NewPointRelativeToPoint | — | `public PointRelativeToPoint NewPointRelativeToPoint ( Reference hostPointReference )` |
| Method | NewProjectDocument | — | `` |
| Method | NewProjectDocument(String) | — | `public virtual Document NewProjectDocument ( string templateFileName )` |
| Method | NewProjectDocument(UnitSystem) | — | `public Document NewProjectDocument ( UnitSystem unitSystem )` |
| Method | NewProjectPosition | — | `public ProjectPosition NewProjectPosition ( double ew , double ns , double elevation , double angle )` |
| Method | NewProjectTemplateDocument | — | `public virtual Document NewProjectTemplateDocument ( string templateFilename )` |
| Method | NewReferenceArray | — | `public ReferenceArray NewReferenceArray ()` |
| Method | NewReferencePointArray | — | `public ReferencePointArray NewReferencePointArray ()` |
| Method | NewSpaceSet | — | `public SpaceSet NewSpaceSet ()` |
| Method | NewTypeBinding | — | `` |
| Method | NewTypeBinding | — | `public TypeBinding NewTypeBinding ()` |
| Method | NewTypeBinding(CategorySet) | — | `public TypeBinding NewTypeBinding ( CategorySet categorySet )` |
| Method | NewUV | — | `` |
| Method | NewUV | — | `public UV NewUV ()` |
| Method | NewUV(Double, Double) | — | `public UV NewUV ( double u , double v )` |
| Method | NewUV(UV) | — | `public UV NewUV ( UV uv )` |
| Method | NewVertexIndexPair | — | `public VertexIndexPair NewVertexIndexPair ( int iTop , int iBottom )` |
| Method | NewVertexIndexPairArray | — | `public VertexIndexPairArray NewVertexIndexPairArray ()` |
| Method | NewViewSet | — | `public ViewSet NewViewSet ()` |
| Method | NewXYZ | — | `` |
| Method | NewXYZ | — | `public XYZ NewXYZ ()` |
| Method | NewXYZ(Double, Double, Double) | — | `public XYZ NewXYZ ( double x , double y , double z )` |
| Method | NewXYZ(XYZ) | — | `public XYZ NewXYZ ( XYZ xyz )` |
| Method | OpenDocumentFile | — | `` |
| Method | OpenDocumentFile(ModelPath, OpenOptions) | — | `public Document OpenDocumentFile ( ModelPath modelPath , OpenOptions openOptions )` |
| Method | OpenDocumentFile(ModelPath, OpenOptions, IOpenFromCloudCallback) | — | `public Document OpenDocumentFile ( ModelPath modelPath , OpenOptions openOptions , IOpenFromCloudCallback openFromCloudCallback )` |
| Method | OpenDocumentFile(String) | — | `public Document OpenDocumentFile ( string fileName )` |
| Method | OpenIFCDocument | — | `` |
| Method | OpenIFCDocument(String) | — | `public Document OpenIFCDocument ( string fileName )` |
| Method | OpenIFCDocument(String, IFCImportOptions) | — | `public Document OpenIFCDocument ( string fileName , IFCImportOptions importOptions )` |
| Method | OpenSharedParameterFile | — | `public DefinitionFile OpenSharedParameterFile ()` |
| Method | PurgeReleasedAPIObjects | — | `public void PurgeReleasedAPIObjects ()` |
| Method | RegisterFailuresProcessor | — | `public static void RegisterFailuresProcessor ( IFailuresProcessor processor )` |
| Method | SetLibraryPaths | — | `public void SetLibraryPaths ( IDictionary < string , string > paths )` |
| Method | SetSystemsAnalysisWorkflows | — | `public void SetSystemsAnalysisWorkflows ( IDictionary < string , string > paths )` |
| Method | UpdateRenderAppearanceLibrary | — | `public void UpdateRenderAppearanceLibrary ()` |
| Method | WriteJournalComment | — | `public void WriteJournalComment ( string comment , bool timeStamp )` |
| Property | ActiveAddInId | — | `public AddInId ActiveAddInId { get ; }` |
| Property | AllUsersAddinsLocation | — | `public string AllUsersAddinsLocation { get ; }` |
| Property | AllowNavigationDuringRedraw | — | `public bool AllowNavigationDuringRedraw { get ; set ; }` |
| Property | AngleTolerance | — | `public double AngleTolerance { get ; }` |
| Property | BackgroundColor | — | `public Color BackgroundColor { get ; set ; }` |
| Property | Cities | — | `public CitySet Cities { get ; }` |
| Property | Create | — | `public Application Create { get ; }` |
| Property | CurrentRevitServerAccelerator | — | `public string CurrentRevitServerAccelerator { get ; set ; }` |
| Property | CurrentUserAddinsLocation | — | `public string CurrentUserAddinsLocation { get ; }` |
| Property | CurrentUsersAddinsDataFolderPath | — | `public string CurrentUsersAddinsDataFolderPath { get ; }` |
| Property | CurrentUsersDataFolderPath | — | `public string CurrentUsersDataFolderPath { get ; }` |
| Property | DefaultIFCProjectTemplate | — | `public string DefaultIFCProjectTemplate { get ; }` |
| Property | DefaultProjectTemplate | — | `public string DefaultProjectTemplate { get ; }` |
| Property | DefaultViewDiscipline | — | `public ViewDiscipline DefaultViewDiscipline { get ; set ; }` |
| Property | Documents | — | `public virtual DocumentSet Documents { get ; }` |
| Property | ExportIFCCategoryTable | — | `public string ExportIFCCategoryTable { get ; }` |
| Property | FamilyTemplatePath | — | `public string FamilyTemplatePath { get ; }` |
| Property | ImportIFCCategoryTable | — | `public string ImportIFCCategoryTable { get ; }` |
| Property | IsArchitectureEnabled | — | `public bool IsArchitectureEnabled { get ; set ; }` |
| Property | IsElectricalAnalysisEnabled | — | `public bool IsElectricalAnalysisEnabled { get ; set ; }` |
| Property | IsElectricalEnabled | — | `public bool IsElectricalEnabled { get ; set ; }` |
| Property | IsEnergyAnalysisEnabled | — | `public bool IsEnergyAnalysisEnabled { get ; set ; }` |
| Property | IsInfrastructureEnabled | — | `public bool IsInfrastructureEnabled { get ; set ; }` |
| Property | IsLoggedIn | — | `public static bool IsLoggedIn { get ; }` |
| Property | IsMassingEnabled | — | `public bool IsMassingEnabled { get ; set ; }` |
| Property | IsMechanicalAnalysisEnabled | — | `public bool IsMechanicalAnalysisEnabled { get ; set ; }` |
| Property | IsMechanicalEnabled | — | `public bool IsMechanicalEnabled { get ; set ; }` |
| Property | IsPipingAnalysisEnabled | — | `public bool IsPipingAnalysisEnabled { get ; set ; }` |
| Property | IsPipingEnabled | — | `public bool IsPipingEnabled { get ; set ; }` |
| Property | IsRouteAnalysisEnabled | — | `public bool IsRouteAnalysisEnabled { get ; set ; }` |
| Property | IsStructuralAnalysisEnabled | — | `public bool IsStructuralAnalysisEnabled { get ; set ; }` |
| Property | IsStructureEnabled | — | `public bool IsStructureEnabled { get ; set ; }` |
| Property | IsSystemsEnabled | — | `public bool IsSystemsEnabled { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | Language | — | `public LanguageType Language { get ; }` |
| Property | LoginUserId | — | `public string LoginUserId { get ; }` |
| Property | MinimumThickness | — | `public static double MinimumThickness { get ; }` |
| Property | PointCloudsRootPath | — | `public string PointCloudsRootPath { get ; }` |
| Property | Product | — | `public ProductType Product { get ; }` |
| Property | RecordingJournalFilename | — | `public string RecordingJournalFilename { get ; }` |
| Property | SharedComponentsLocation | — | `public string SharedComponentsLocation { get ; }` |
| Property | SharedParametersFilename | — | `public string SharedParametersFilename { get ; set ; }` |
| Property | ShortCurveTolerance | — | `public double ShortCurveTolerance { get ; }` |
| Property | ShowGraphicalOpenEndsAreaBasedLoadBoundaryDisconnects | — | `public bool ShowGraphicalOpenEndsAreaBasedLoadBoundaryDisconnects { get ; set ; }` |
| Property | ShowGraphicalWarningCableTrayConduitDisconnects | — | `public bool ShowGraphicalWarningCableTrayConduitDisconnects { get ; set ; }` |
| Property | ShowGraphicalWarningDuctDisconnects | — | `public bool ShowGraphicalWarningDuctDisconnects { get ; set ; }` |
| Property | ShowGraphicalWarningElectricalDisconnects | — | `public bool ShowGraphicalWarningElectricalDisconnects { get ; set ; }` |
| Property | ShowGraphicalWarningHangerDisconnects | — | `public bool ShowGraphicalWarningHangerDisconnects { get ; set ; }` |
| Property | ShowGraphicalWarningPipeDisconnects | — | `public bool ShowGraphicalWarningPipeDisconnects { get ; set ; }` |
| Property | SubVersionNumber | — | `public string SubVersionNumber { get ; }` |
| Property | SystemsAnalysisWorkfilesRootPath | — | `public string SystemsAnalysisWorkfilesRootPath { get ; }` |
| Property | Username | — | `public string Username { get ; }` |
| Property | VersionBuild | — | `public string VersionBuild { get ; }` |
| Property | VersionName | — | `public string VersionName { get ; }` |
| Property | VersionNumber | — | `public string VersionNumber { get ; }` |
| Property | VertexTolerance | — | `public double VertexTolerance { get ; }` |