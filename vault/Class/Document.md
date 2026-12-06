---
type: Document
namespace: Autodesk.Revit.DB
version: 2026
members: 261
tags: [revit-api, class]
---

# Document

`Autodesk.Revit.DB.Document` · Revit 2026 · 261 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Event | DocumentClosing | — | `public event EventHandler < DocumentClosingEventArgs > DocumentClosing` |
| Event | DocumentPrinted | — | `public event EventHandler < DocumentPrintedEventArgs > DocumentPrinted` |
| Event | DocumentPrinting | — | `public event EventHandler < DocumentPrintingEventArgs > DocumentPrinting` |
| Event | DocumentSaved | — | `public event EventHandler < DocumentSavedEventArgs > DocumentSaved` |
| Event | DocumentSavedAs | — | `public event EventHandler < DocumentSavedAsEventArgs > DocumentSavedAs` |
| Event | DocumentSaving | — | `public event EventHandler < DocumentSavingEventArgs > DocumentSaving` |
| Event | DocumentSavingAs | — | `public event EventHandler < DocumentSavingAsEventArgs > DocumentSavingAs` |
| Event | ViewPrinted | — | `public event EventHandler < ViewPrintedEventArgs > ViewPrinted` |
| Event | ViewPrinting | — | `public event EventHandler < ViewPrintingEventArgs > ViewPrinting` |
| Method | AcquireCoordinates | — | `public void AcquireCoordinates ( ElementId linkInstanceId )` |
| Method | AutoJoinElements | — | `public void AutoJoinElements ()` |
| Method | CanEnableCloudWorksharing | — | `public bool CanEnableCloudWorksharing ()` |
| Method | CanEnableWorksharing | — | `public bool CanEnableWorksharing ()` |
| Method | Close | — | `` |
| Method | Close | — | `public bool Close ()` |
| Method | Close(Boolean) | — | `public bool Close ( bool saveModified )` |
| Method | CombineElements | — | `public GeomCombination CombineElements ( CombinableElementArray members )` |
| Method | ConvertDetailToModelCurves | — | `public ModelCurveArray ConvertDetailToModelCurves ( View view , DetailCurveArray detailCurves )` |
| Method | ConvertModelToDetailCurves | — | `public DetailCurveArray ConvertModelToDetailCurves ( View view , ModelCurveArray modelCurves )` |
| Method | ConvertModelToSymbolicCurves | — | `public SymbolicCurveArray ConvertModelToSymbolicCurves ( View view , ModelCurveArray modelCurves )` |
| Method | ConvertSymbolicToModelCurves | — | `public ModelCurveArray ConvertSymbolicToModelCurves ( View view , SymbolicCurveArray symbolicCurve )` |
| Method | Delete | — | `` |
| Method | Delete(ElementId) | — | `public ICollection < ElementId > Delete ( ElementId elementId )` |
| Method | Delete(ICollection<ElementId>) | — | `public ICollection < ElementId > Delete ( ICollection < ElementId > elementIds )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | EditFamily | — | `public Document EditFamily ( Family loadedFamily )` |
| Method | EnableCloudWorksharing | — | `public void EnableCloudWorksharing ()` |
| Method | EnableWorksharing | — | `public void EnableWorksharing ( string worksetNameGridLevel , string worksetName )` |
| Method | Equals | — | `public override bool Equals ( Object obj )` |
| Method | EraseSchemaAndAllEntities | — | `public void EraseSchemaAndAllEntities ( Schema schema )` |
| Method | Export | — | `` |
| Method | Export(String, IList<ElementId>, PDFExportOptions) | — | `public bool Export ( string folder , IList < ElementId > viewIds , PDFExportOptions options )` |
| Method | Export(String, String, GBXMLExportOptions) | — | `public bool Export ( string folder , string name , GBXMLExportOptions options )` |
| Method | Export(String, String, ICollection<ElementId>, DGNExportOptions) | — | `public bool Export ( string folder , string name , ICollection < ElementId > views , DGNExportOptions options )` |
| Method | Export(String, String, ICollection<ElementId>, DWGExportOptions) | — | `public bool Export ( string folder , string name , ICollection < ElementId > views , DWGExportOptions options )` |
| Method | Export(String, String, ICollection<ElementId>, DXFExportOptions) | — | `public bool Export ( string folder , string name , ICollection < ElementId > views , DXFExportOptions options )` |
| Method | Export(String, String, ICollection<ElementId>, SATExportOptions) | — | `public bool Export ( string folder , string name , ICollection < ElementId > views , SATExportOptions options )` |
| Method | Export(String, String, IFCExportOptions) | — | `public bool Export ( string folder , string name , IFCExportOptions options )` |
| Method | Export(String, String, NavisworksExportOptions) | — | `public void Export ( string folder , string name , NavisworksExportOptions options )` |
| Method | Export(String, String, OBJExportOptions) | — | `public bool Export ( string folder , string name , OBJExportOptions options )` |
| Method | Export(String, String, STEPExportOptions) | — | `public bool Export ( string folder , string name , STEPExportOptions options )` |
| Method | Export(String, String, STLExportOptions) | — | `public bool Export ( string folder , string name , STLExportOptions options )` |
| Method | Export(String, String, ViewSet, DWFExportOptions) | — | `public bool Export ( string folder , string name , ViewSet views , DWFExportOptions options )` |
| Method | Export(String, String, ViewSet, DWFXExportOptions) | — | `public bool Export ( string folder , string name , ViewSet views , DWFXExportOptions options )` |
| Method | Export(String, String, ViewSet, FBXExportOptions) | — | `public bool Export ( string folder , string name , ViewSet views , FBXExportOptions options )` |
| Method | ExportImage | — | `public void ExportImage ( ImageExportOptions options )` |
| Method | GetActiveEditMode | — | `public EditModeType GetActiveEditMode ()` |
| Method | GetAllUnusedElements | — | `public ISet < ElementId > GetAllUnusedElements ( ISet < ElementId > categories )` |
| Method | GetChangedElements | — | `public DocumentDifference GetChangedElements ( Guid baseVersionGUID )` |
| Method | GetCloudFolderId | — | `public string GetCloudFolderId ( bool forceRefresh )` |
| Method | GetCloudModelPath | — | `public ModelPath GetCloudModelPath ()` |
| Method | GetCloudModelUrn | — | `public string GetCloudModelUrn ()` |
| Method | GetDefaultElementTypeId | — | `public ElementId GetDefaultElementTypeId ( ElementTypeGroup defaultTypeId )` |
| Method | GetDefaultFamilyTypeId | — | `public ElementId GetDefaultFamilyTypeId ( ElementId familyCategoryId )` |
| Method | GetDocumentPreviewSettings | — | `public DocumentPreviewSettings GetDocumentPreviewSettings ()` |
| Method | GetDocumentVersion | — | `public static DocumentVersion GetDocumentVersion ( Document doc )` |
| Method | GetElement | — | `` |
| Method | GetElement(ElementId) | — | `public Element GetElement ( ElementId id )` |
| Method | GetElement(Reference) | — | `public Element GetElement ( Reference reference )` |
| Method | GetElement(String) | — | `public Element GetElement ( string uniqueId )` |
| Method | GetHashCode | — | `public override int GetHashCode ()` |
| Method | GetHubId | — | `public string GetHubId ()` |
| Method | GetPaintedMaterial | — | `public ElementId GetPaintedMaterial ( ElementId elementId , Face face )` |
| Method | GetPrintSettingIds | — | `public ICollection < ElementId > GetPrintSettingIds ()` |
| Method | GetProjectId | — | `public string GetProjectId ()` |
| Method | GetRoomAtPoint | — | `` |
| Method | GetRoomAtPoint(XYZ) | — | `public Room GetRoomAtPoint ( XYZ point )` |
| Method | GetRoomAtPoint(XYZ, Phase) | — | `public Room GetRoomAtPoint ( XYZ point , Phase phase )` |
| Method | GetSpaceAtPoint | — | `` |
| Method | GetSpaceAtPoint(XYZ) | — | `public Space GetSpaceAtPoint ( XYZ point )` |
| Method | GetSpaceAtPoint(XYZ, Phase) | — | `public Space GetSpaceAtPoint ( XYZ point , Phase phase )` |
| Method | GetSubelement | — | `` |
| Method | GetSubelement(ElementId, Int32) | — | `public Subelement GetSubelement ( ElementId id , int subId )` |
| Method | GetSubelement(Reference) | — | `public Subelement GetSubelement ( Reference reference )` |
| Method | GetSubelement(String) | — | `public Subelement GetSubelement ( string uniqueId )` |
| Method | GetTypeOfStorage | — | `public StorageType GetTypeOfStorage ( ForgeTypeId parameterTypeId )` |
| Method | GetUnits | — | `public Units GetUnits ()` |
| Method | GetUnusedElements | — | `public ISet < ElementId > GetUnusedElements ( ISet < ElementId > categories )` |
| Method | GetWarnings | — | `public IList < FailureMessage > GetWarnings ()` |
| Method | GetWorksetId | — | `public WorksetId GetWorksetId ( ElementId id )` |
| Method | GetWorksetTable | — | `public WorksetTable GetWorksetTable ()` |
| Method | GetWorksharingCentralModelPath | — | `public ModelPath GetWorksharingCentralModelPath ()` |
| Method | HasAllChangesFromCentral | — | `public bool HasAllChangesFromCentral ()` |
| Method | Import | — | `` |
| Method | Import(String, AXMImportOptions, View) | — | `public ElementId Import ( string file , AXMImportOptions options , View pDBView )` |
| Method | Import(String, DGNImportOptions, View, ElementId) | — | `public bool Import ( string file , DGNImportOptions options , View pDBView , out ElementId elementId )` |
| Method | Import(String, DWGImportOptions, View, ElementId) | — | `public bool Import ( string file , DWGImportOptions options , View pDBView , out ElementId elementId )` |
| Method | Import(String, GBXMLImportOptions) | — | `public bool Import ( string file , GBXMLImportOptions options )` |
| Method | Import(String, ImportOptions3DM, View) | — | `public ElementId Import ( string file , ImportOptions3DM options , View pDBView )` |
| Method | Import(String, OBJImportOptions, View) | — | `public ElementId Import ( string file , OBJImportOptions options , View pDBView )` |
| Method | Import(String, SATImportOptions, View) | — | `public ElementId Import ( string file , SATImportOptions options , View pDBView )` |
| Method | Import(String, SKPImportOptions, View) | — | `public ElementId Import ( string file , SKPImportOptions options , View pDBView )` |
| Method | Import(String, STEPImportOptions, View) | — | `public ElementId Import ( string file , STEPImportOptions options , View pDBView )` |
| Method | Import(String, STLImportOptions, View) | — | `public ElementId Import ( string file , STLImportOptions options , View pDBView )` |
| Method | IsBackgroundCalculationInProgress | — | `public bool IsBackgroundCalculationInProgress ()` |
| Method | IsDefaultElementTypeIdValid | — | `public bool IsDefaultElementTypeIdValid ( ElementTypeGroup defaultTypeId , ElementId typeId )` |
| Method | IsDefaultFamilyTypeIdValid | — | `public bool IsDefaultFamilyTypeIdValid ( ElementId familyCategoryId , ElementId familyTypeId )` |
| Method | IsInEditMode | — | `public bool IsInEditMode ()` |
| Method | IsPainted | — | `public bool IsPainted ( ElementId elementId , Face face )` |
| Method | IsValidVersionGUID | — | `public static bool IsValidVersionGUID ( Document document , Guid versionGUID )` |
| Method | Link | — | `` |
| Method | Link(String, DGNImportOptions, View, ElementId) | — | `public bool Link ( string file , DGNImportOptions options , View pDBView , out ElementId elementId )` |
| Method | Link(String, DWFImportOptions) | — | `public IList < ElementId > Link ( string file , DWFImportOptions options )` |
| Method | Link(String, DWGImportOptions, View, ElementId) | — | `public bool Link ( string file , DWGImportOptions options , View pDBView , out ElementId elementId )` |
| Method | Link(String, ImportOptions3DM, View) | — | `public ElementId Link ( string file , ImportOptions3DM options , View pDBView )` |
| Method | Link(String, OBJImportOptions, View) | — | `public ElementId Link ( string file , OBJImportOptions options , View pDBView )` |
| Method | Link(String, SATImportOptions, View) | — | `public ElementId Link ( string file , SATImportOptions options , View pDBView )` |
| Method | Link(String, SKPImportOptions, View) | — | `public ElementId Link ( string file , SKPImportOptions options , View pDBView )` |
| Method | Link(String, STEPImportOptions, View) | — | `public ElementId Link ( string file , STEPImportOptions options , View pDBView )` |
| Method | Link(String, STLImportOptions, View) | — | `public ElementId Link ( string file , STLImportOptions options , View pDBView )` |
| Method | LoadFamily | — | `` |
| Method | LoadFamily(Document) | — | `public Family LoadFamily ( Document targetDocument )` |
| Method | LoadFamily(Document, IFamilyLoadOptions) | — | `public Family LoadFamily ( Document targetDocument , IFamilyLoadOptions familyLoadOptions )` |
| Method | LoadFamily(String) | — | `public bool LoadFamily ( string filename )` |
| Method | LoadFamily(String, Family) | — | `public bool LoadFamily ( string filename , out Family family )` |
| Method | LoadFamily(String, IFamilyLoadOptions, Family) | — | `public bool LoadFamily ( string filename , IFamilyLoadOptions familyLoadOptions , out Family family )` |
| Method | LoadFamilySymbol | — | `` |
| Method | LoadFamilySymbol(String, String) | — | `public bool LoadFamilySymbol ( string filename , string name )` |
| Method | LoadFamilySymbol(String, String, FamilySymbol) | — | `public bool LoadFamilySymbol ( string filename , string name , out FamilySymbol symbol )` |
| Method | LoadFamilySymbol(String, String, IFamilyLoadOptions, FamilySymbol) | — | `public bool LoadFamilySymbol ( string filename , string name , IFamilyLoadOptions familyLoadOptions , out FamilySymbol symbol )` |
| Method | MakeTransientElements | — | `public void MakeTransientElements ( ITransientElementMaker maker )` |
| Method | NewArea | — | `public Area NewArea ( ViewPlan areaView , UV point )` |
| Method | NewAreaBoundaryConditions | — | `` |
| Method | NewAreaBoundaryConditions(Element, TranslationRotationValue, Double, TranslationRotationValue, Double, TranslationRotationValue, Double) | — | `public BoundaryConditions NewAreaBoundaryConditions ( Element hostElement , TranslationRotationValue X_Translation , double X_TranslationSpringModulus , TranslationRotationValue Y_Translation , double Y_TranslationSpring` |
| Method | NewAreaBoundaryConditions(Reference, TranslationRotationValue, Double, TranslationRotationValue, Double, TranslationRotationValue, Double) | — | `public BoundaryConditions NewAreaBoundaryConditions ( Reference reference , TranslationRotationValue X_Translation , double X_TranslationSpringModulus , TranslationRotationValue Y_Translation , double Y_TranslationSpring` |
| Method | NewAreaBoundaryLine | — | `public ModelCurve NewAreaBoundaryLine ( SketchPlane sketchPlane , Curve geometryCurve , ViewPlan areaView )` |
| Method | NewAreaTag | — | `public AreaTag NewAreaTag ( ViewPlan areaView , Area room , UV point )` |
| Method | NewAreas | — | `public ElementSet NewAreas ( List < AreaCreationData > dataList )` |
| Method | NewCrossFitting | — | `public FamilyInstance NewCrossFitting ( Connector connector1 , Connector connector2 , Connector connector3 , Connector connector4 )` |
| Method | NewCurtainSystem | — | `public CurtainSystem NewCurtainSystem ( FaceArray faces , CurtainSystemType curtainSystemType )` |
| Method | NewCurtainSystem2 | — | `public ICollection < ElementId > NewCurtainSystem2 ( ReferenceArray faces , CurtainSystemType curtainSystemType )` |
| Method | NewElbowFitting | — | `public FamilyInstance NewElbowFitting ( Connector connector1 , Connector connector2 )` |
| Method | NewExtrusionRoof | — | `public ExtrusionRoof NewExtrusionRoof ( CurveArray profile , ReferencePlane refPlane , Level level , RoofType roofType , double extrusionStart , double extrusionEnd )` |
| Method | NewFamilyInstance | — | `` |
| Method | NewFamilyInstance(Curve, FamilySymbol, Level, StructuralType) | — | `public FamilyInstance NewFamilyInstance ( Curve curve , FamilySymbol symbol , Level level , StructuralType structuralType )` |
| Method | NewFamilyInstance(XYZ, FamilySymbol, Element, Level, StructuralType) | — | `public FamilyInstance NewFamilyInstance ( XYZ location , FamilySymbol symbol , Element host , Level level , StructuralType structuralType )` |
| Method | NewFascia | — | `` |
| Method | NewFascia(FasciaType, Reference) | — | `public Fascia NewFascia ( FasciaType FasciaType , Reference reference )` |
| Method | NewFascia(FasciaType, ReferenceArray) | — | `public Fascia NewFascia ( FasciaType FasciaType , ReferenceArray references )` |
| Method | NewFlexDuct | — | `` |
| Method | NewFlexDuct(Connector, Connector, FlexDuctType) | — | `public FlexDuct NewFlexDuct ( Connector connector1 , Connector connector2 , FlexDuctType ductType )` |
| Method | NewFlexDuct(Connector, IList<XYZ>, FlexDuctType) | — | `public FlexDuct NewFlexDuct ( Connector connector , IList < XYZ > points , FlexDuctType ductType )` |
| Method | NewFlexDuct(IList<XYZ>, FlexDuctType) | — | `public FlexDuct NewFlexDuct ( IList < XYZ > points , FlexDuctType ductType )` |
| Method | NewFlexPipe | — | `` |
| Method | NewFlexPipe(Connector, Connector, FlexPipeType) | — | `public FlexPipe NewFlexPipe ( Connector connector1 , Connector connector2 , FlexPipeType pipeType )` |
| Method | NewFlexPipe(Connector, IList<XYZ>, FlexPipeType) | — | `public FlexPipe NewFlexPipe ( Connector connector , IList < XYZ > points , FlexPipeType pipeType )` |
| Method | NewFlexPipe(IList<XYZ>, FlexPipeType) | — | `public FlexPipe NewFlexPipe ( IList < XYZ > points , FlexPipeType pipeType )` |
| Method | NewFootPrintRoof | — | `public FootPrintRoof NewFootPrintRoof ( CurveArray footPrint , Level level , RoofType roofType , out ModelCurveArray footPrintToModelCurvesMapping )` |
| Method | NewGutter | — | `` |
| Method | NewGutter(GutterType, Reference) | — | `public Gutter NewGutter ( GutterType GutterType , Reference reference )` |
| Method | NewGutter(GutterType, ReferenceArray) | — | `public Gutter NewGutter ( GutterType GutterType , ReferenceArray references )` |
| Method | NewLineBoundaryConditions | — | `` |
| Method | NewLineBoundaryConditions(Element, TranslationRotationValue, Double, TranslationRotationValue, Double, TranslationRotationValue, Double, TranslationRotationValue, Double) | — | `public BoundaryConditions NewLineBoundaryConditions ( Element hostElement , TranslationRotationValue X_Translation , double X_TranslationSpringModulus , TranslationRotationValue Y_Translation , double Y_TranslationSpring` |
| Method | NewLineBoundaryConditions(Reference, TranslationRotationValue, Double, TranslationRotationValue, Double, TranslationRotationValue, Double, TranslationRotationValue, Double) | — | `public BoundaryConditions NewLineBoundaryConditions ( Reference reference , TranslationRotationValue X_Translation , double X_TranslationSpringModulus , TranslationRotationValue Y_Translation , double Y_TranslationSpring` |
| Method | NewMechanicalSystem | — | `public MechanicalSystem NewMechanicalSystem ( Connector baseEquipmentConnector , ConnectorSet connectors , DuctSystemType ductSystemType )` |
| Method | NewOpening | — | `` |
| Method | NewOpening(Element, CurveArray, Boolean) | — | `public Opening NewOpening ( Element hostElement , CurveArray profile , bool bPerpendicularFace )` |
| Method | NewOpening(Element, CurveArray, eRefFace) | — | `public Opening NewOpening ( Element famInstElement , CurveArray profile , eRefFace iFace )` |
| Method | NewOpening(Level, Level, CurveArray) | — | `public Opening NewOpening ( Level bottomLevel , Level topLevel , CurveArray profile )` |
| Method | NewOpening(Wall, XYZ, XYZ) | — | `public Opening NewOpening ( Wall wall , XYZ pntStart , XYZ pntEnd )` |
| Method | NewPipingSystem | — | `public PipingSystem NewPipingSystem ( Connector baseEquipmentConnector , ConnectorSet connectors , PipeSystemType pipingSystemType )` |
| Method | NewPointBoundaryConditions | — | `public BoundaryConditions NewPointBoundaryConditions ( Reference reference , TranslationRotationValue X_Translation , double X_TranslationSpringModulus , TranslationRotationValue Y_Translation , double Y_TranslationSprin` |
| Method | NewRoom | — | `` |
| Method | NewRoom(Level, UV) | — | `public Room NewRoom ( Level level , UV point )` |
| Method | NewRoom(Phase) | — | `public Room NewRoom ( Phase phase )` |
| Method | NewRoom(Room, PlanCircuit) | — | `public Room NewRoom ( Room room , PlanCircuit circuit )` |
| Method | NewRoomBoundaryLines | — | `public ModelCurveArray NewRoomBoundaryLines ( SketchPlane sketchPlane , CurveArray curves , View view )` |
| Method | NewRoomTag | — | `public RoomTag NewRoomTag ( LinkElementId roomId , UV point , ElementId viewId )` |
| Method | NewRooms2 | — | `` |
| Method | NewRooms2(Level) | — | `public ICollection < ElementId > NewRooms2 ( Level level )` |
| Method | NewRooms2(Level, Phase) | — | `public ICollection < ElementId > NewRooms2 ( Level level , Phase phase )` |
| Method | NewRooms2(Phase, Int32) | — | `public ICollection < ElementId > NewRooms2 ( Phase phase , int count )` |
| Method | NewSlabEdge | — | `` |
| Method | NewSlabEdge(SlabEdgeType, Reference) | — | `public SlabEdge NewSlabEdge ( SlabEdgeType SlabEdgeType , Reference reference )` |
| Method | NewSlabEdge(SlabEdgeType, ReferenceArray) | — | `public SlabEdge NewSlabEdge ( SlabEdgeType SlabEdgeType , ReferenceArray references )` |
| Method | NewSpace | — | `` |
| Method | NewSpace(Level, Phase, UV) | — | `public Space NewSpace ( Level level , Phase phase , UV point )` |
| Method | NewSpace(Level, UV) | — | `public Space NewSpace ( Level level , UV point )` |
| Method | NewSpace(Phase) | — | `public Space NewSpace ( Phase phase )` |
| Method | NewSpaceBoundaryLines | — | `public ModelCurveArray NewSpaceBoundaryLines ( SketchPlane sketchPlane , CurveArray curves , View view )` |
| Method | NewSpaceTag | — | `public SpaceTag NewSpaceTag ( Space space , UV point , View view )` |
| Method | NewSpaces2 | — | `` |
| Method | NewSpaces2(Level, Phase, View) | — | `public ICollection < ElementId > NewSpaces2 ( Level level , Phase phase , View view )` |
| Method | NewSpaces2(Phase, Int32) | — | `public ICollection < ElementId > NewSpaces2 ( Phase phase , int count )` |
| Method | NewSpotCoordinate | — | `public SpotDimension NewSpotCoordinate ( View view , Reference reference , XYZ origin , XYZ bend , XYZ end , XYZ refPt , bool hasLeader )` |
| Method | NewSpotElevation | — | `public SpotDimension NewSpotElevation ( View view , Reference reference , XYZ origin , XYZ bend , XYZ end , XYZ refPt , bool hasLeader )` |
| Method | NewTakeoffFitting | — | `public FamilyInstance NewTakeoffFitting ( Connector connector , MEPCurve curve )` |
| Method | NewTeeFitting | — | `public FamilyInstance NewTeeFitting ( Connector connector1 , Connector connector2 , Connector connector3 )` |
| Method | NewTransitionFitting | — | `public FamilyInstance NewTransitionFitting ( Connector connector1 , Connector connector2 )` |
| Method | NewUnionFitting | — | `public FamilyInstance NewUnionFitting ( Connector connector1 , Connector connector2 )` |
| Method | NewZone | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a future version of Revit. Please use the GenericZone object instead.")] public Zone NewZone ( Level level , Phase phase )` |
| Method | Paint | — | `` |
| Method | Paint(ElementId, Face, ElementId) | — | `public void Paint ( ElementId elementId , Face face , ElementId materialId )` |
| Method | Paint(ElementId, Face, FamilyParameter) | — | `public void Paint ( ElementId elementId , Face face , FamilyParameter familyParameter )` |
| Method | PostFailure | — | `public FailureMessageKey PostFailure ( FailureMessage failure )` |
| Method | Print | — | `` |
| Method | Print(ViewSet) | — | `public void Print ( ViewSet views )` |
| Method | Print(ViewSet, Boolean) | — | `public void Print ( ViewSet views , bool useCurrentPrintSettings )` |
| Method | Print(ViewSet, View) | — | `public void Print ( ViewSet views , View viewTemplate )` |
| Method | Print(ViewSet, View, Boolean) | — | `public void Print ( ViewSet views , View viewTemplate , bool useCurrentPrintSettings )` |
| Method | PublishCoordinates | — | `public void PublishCoordinates ( LinkElementId locationId )` |
| Method | Regenerate | — | `public void Regenerate ()` |
| Method | ReloadLatest | — | `public void ReloadLatest ( ReloadLatestOptions reloadOptions )` |
| Method | RemovePaint | — | `public void RemovePaint ( ElementId elementId , Face face )` |
| Method | ResetSharedCoordinates | — | `public void ResetSharedCoordinates ()` |
| Method | Save | — | `` |
| Method | Save | — | `public void Save ()` |
| Method | Save(SaveOptions) | — | `public void Save ( SaveOptions options )` |
| Method | SaveAs | — | `` |
| Method | SaveAs(ModelPath, SaveAsOptions) | — | `public void SaveAs ( ModelPath path , SaveAsOptions options )` |
| Method | SaveAs(String) | — | `public void SaveAs ( string filepath )` |
| Method | SaveAs(String, SaveAsOptions) | — | `public void SaveAs ( string filepath , SaveAsOptions options )` |
| Method | SaveAsCloudModel | — | `public void SaveAsCloudModel ( Guid accountId , Guid projectId , string folderId , string modelName )` |
| Method | SaveCloudModel | — | `public void SaveCloudModel ()` |
| Method | SaveToProjectAsImage | — | `public ElementId SaveToProjectAsImage ( ImageExportOptions options )` |
| Method | SeparateElements | — | `public void SeparateElements ( CombinableElementArray members )` |
| Method | SetDefaultElementTypeId | — | `public void SetDefaultElementTypeId ( ElementTypeGroup defaultTypeId , ElementId typeId )` |
| Method | SetDefaultFamilyTypeId | — | `public void SetDefaultFamilyTypeId ( ElementId familyCategoryId , ElementId familyTypeId )` |
| Method | SetUnits | — | `public void SetUnits ( Units units )` |
| Method | SynchronizeWithCentral | — | `public void SynchronizeWithCentral ( TransactWithCentralOptions transactOptions , SynchronizeWithCentralOptions syncOptions )` |
| Method | UnpostFailure | — | `public void UnpostFailure ( FailureMessageKey messageKey )` |
| Property | ActiveProjectLocation | — | `public ProjectLocation ActiveProjectLocation { get ; set ; }` |
| Property | ActiveView | — | `public View ActiveView { get ; }` |
| Property | Application | — | `public Application Application { get ; }` |
| Property | Create | — | `public Document Create { get ; }` |
| Property | CreationGUID | — | `public Guid CreationGUID { get ; }` |
| Property | DisplayUnitSystem | — | `public DisplayUnit DisplayUnitSystem { get ; }` |
| Property | FamilyCreate | — | `public FamilyItemFactory FamilyCreate { get ; }` |
| Property | FamilyManager | — | `public FamilyManager FamilyManager { get ; }` |
| Property | IsDetached | — | `public bool IsDetached { get ; }` |
| Property | IsFamilyDocument | — | `public bool IsFamilyDocument { get ; }` |
| Property | IsLinked | — | `public bool IsLinked { get ; }` |
| Property | IsModelInCloud | — | `public bool IsModelInCloud { get ; }` |
| Property | IsModifiable | — | `public bool IsModifiable { get ; }` |
| Property | IsModified | — | `public bool IsModified { get ; }` |
| Property | IsReadOnly | — | `public bool IsReadOnly { get ; }` |
| Property | IsReadOnlyFile | — | `public bool IsReadOnlyFile { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | IsWorkshared | — | `public bool IsWorkshared { get ; }` |
| Property | MassDisplayTemporaryOverride | — | `public MassDisplayTemporaryOverrideType MassDisplayTemporaryOverride { get ; set ; }` |
| Property | MullionTypes | — | `public MullionTypeSet MullionTypes { get ; }` |
| Property | OwnerFamily | — | `public Family OwnerFamily { get ; }` |
| Property | PanelTypes | — | `public PanelTypeSet PanelTypes { get ; }` |
| Property | ParameterBindings | — | `public BindingMap ParameterBindings { get ; }` |
| Property | PathName | — | `public string PathName { get ; }` |
| Property | Phases | — | `public PhaseArray Phases { get ; }` |
| Property | PlanTopologies | — | `` |
| Property | PlanTopologies | — | `public PlanTopologySet PlanTopologies { get ; }` |
| Property | PlanTopologies(Phase) | — | `public PlanTopologySet this [ Phase phase ] { get ; }` |
| Property | PlanTopology | — | `` |
| Property | PlanTopology(Level) | — | `public PlanTopology this [ Level level ] { get ; }` |
| Property | PlanTopology(Level, Phase) | — | `public PlanTopology this [ Level level , Phase phase ] { get ; }` |
| Property | PrintManager | — | `public PrintManager PrintManager { get ; }` |
| Property | ProjectInformation | — | `public ProjectInfo ProjectInformation { get ; }` |
| Property | ProjectLocations | — | `public ProjectLocationSet ProjectLocations { get ; }` |
| Property | ReactionsAreUpToDate | — | `public bool ReactionsAreUpToDate { get ; }` |
| Property | Settings | — | `public Settings Settings { get ; }` |
| Property | SiteLocation | — | `public SiteLocation SiteLocation { get ; }` |
| Property | Title | — | `public string Title { get ; }` |
| Property | TypeOfStorage | — | `public StorageType this [ BuiltInParameter A_0 ] { get ; }` |
| Property | WorksharingCentralGUID | — | `public Guid WorksharingCentralGUID { get ; }` |