---
type: FabricationPart
namespace: Autodesk.Revit.DB
version: 2026
members: 125
tags: [revit-api, class]
---

# FabricationPart

`Autodesk.Revit.DB.FabricationPart` · Revit 2026 · 125 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddPartCustomData | — | `public bool AddPartCustomData ( int customId )` |
| Method | AdjustEndLength | — | `public double AdjustEndLength ( Connector connector , double lengthToAdjust , bool totalLengthOnly )` |
| Method | AlignPartByConnector | — | `public static bool AlignPartByConnector ( Document document , Connector connector , XYZ position , double rotation , double rotationPerpendicular , double slope , FabricationPartJustification justification , Transform tr` |
| Method | AlignPartByConnectorToConnector | — | `public static bool AlignPartByConnectorToConnector ( Document document , Connector connector , Connector fixedConnector , double rotation , double slope , FabricationPartJustification justification )` |
| Method | AlignPartByConnectors | — | `public static bool AlignPartByConnectors ( Document document , Connector connector , Connector toConnector , double axisRotation )` |
| Method | AlignPartByInsertionPoint | — | `public static bool AlignPartByInsertionPoint ( Document document , ElementId partId , XYZ position , double rotation , double rotationPerpendicular , double slope , FabricationPartJustification justification , Transform ` |
| Method | AlignPartByInsertionPointAndCutInToStraight | — | `public static bool AlignPartByInsertionPointAndCutInToStraight ( Document document , ElementId straightId , ElementId partId , XYZ position , double rotation , double slope , bool flip )` |
| Method | CanASlopeBeApplied | — | `public bool CanASlopeBeApplied ()` |
| Method | CanAdjustEndLength | — | `public bool CanAdjustEndLength ( Connector connector )` |
| Method | CanFlipPart | — | `public bool CanFlipPart ()` |
| Method | CanSplitStraight | — | `public bool CanSplitStraight ( XYZ position )` |
| Method | ConnectAndCouple | — | `public static bool ConnectAndCouple ( Document document , Connector connector , Connector toConnector )` |
| Method | Create | — | `` |
| Method | Create(Document, FabricationItemFile, ElementId) | — | `public static FabricationPart Create ( Document document , FabricationItemFile itemFile , ElementId levelId )` |
| Method | Create(Document, FabricationServiceButton, Double, Double, ElementId) | — | `public static FabricationPart Create ( Document document , FabricationServiceButton button , double width , double depth , ElementId levelId )` |
| Method | Create(Document, FabricationServiceButton, Int32, ElementId) | — | `public static FabricationPart Create ( Document document , FabricationServiceButton button , int condition , ElementId levelId )` |
| Method | CreateHanger | — | `` |
| Method | CreateHanger(Document, FabricationServiceButton, ElementId, Connector, Double, Boolean) | — | `public static FabricationPart CreateHanger ( Document document , FabricationServiceButton button , ElementId hostId , Connector hostConnector , double distance , bool attachToStructure )` |
| Method | CreateHanger(Document, FabricationServiceButton, Int32, ElementId) | — | `public static FabricationPart CreateHanger ( Document document , FabricationServiceButton button , int condition , ElementId levelId )` |
| Method | CreateHanger(Document, FabricationServiceButton, Int32, ElementId, Connector, Double, Boolean) | — | `public static FabricationPart CreateHanger ( Document document , FabricationServiceButton button , int condition , ElementId hostId , Connector hostConnector , double distance , bool attachToStructure )` |
| Method | Flip | — | `public bool Flip ()` |
| Method | GetAllFabricationBodyConnectorDefinitions | — | `public IList < int > GetAllFabricationBodyConnectorDefinitions ( Connector connector )` |
| Method | GetAllFabricationDoubleWallConnectorDefinitions | — | `public IList < int > GetAllFabricationDoubleWallConnectorDefinitions ( Connector connector )` |
| Method | GetCalculatedDimensionValue | — | `public string GetCalculatedDimensionValue ( FabricationDimensionDefinition dim )` |
| Method | GetDimensionCalculatedOptions | — | `public IList < string > GetDimensionCalculatedOptions ( FabricationDimensionDefinition dim )` |
| Method | GetDimensionValue | — | `public double GetDimensionValue ( FabricationDimensionDefinition dim )` |
| Method | GetDimensions | — | `public IList < FabricationDimensionDefinition > GetDimensions ()` |
| Method | GetHostedInfo | — | `public FabricationHostedInfo GetHostedInfo ()` |
| Method | GetInsulationLiningGeometry | — | `public GeometryElement GetInsulationLiningGeometry ()` |
| Method | GetPartAncillaryUsage | — | `public IList < FabricationAncillaryUsage > GetPartAncillaryUsage ()` |
| Method | GetPartCustomDataInteger | — | `public int GetPartCustomDataInteger ( int customId )` |
| Method | GetPartCustomDataReal | — | `public double GetPartCustomDataReal ( int customId )` |
| Method | GetPartCustomDataText | — | `public string GetPartCustomDataText ( int customId )` |
| Method | GetProductListEntryCount | — | `public int GetProductListEntryCount ()` |
| Method | GetProductListEntryName | — | `public string GetProductListEntryName ( int index )` |
| Method | GetRodInfo | — | `public FabricationRodInfo GetRodInfo ()` |
| Method | GetTransform | — | `public Transform GetTransform ()` |
| Method | GetVersionHistory | — | `public IList < FabricationVersionInfo > GetVersionHistory ()` |
| Method | HasCustomData | — | `public bool HasCustomData ( int customId )` |
| Method | HasNoConnections | — | `public bool HasNoConnections ()` |
| Method | IsAHanger | — | `public bool IsAHanger ()` |
| Method | IsAStraight | — | `public bool IsAStraight ()` |
| Method | IsATap | — | `public bool IsATap ()` |
| Method | IsDimensionCalculated | — | `public bool IsDimensionCalculated ( FabricationDimensionDefinition dim )` |
| Method | IsProductList | — | `public bool IsProductList ()` |
| Method | IsProductListEntryCompatibleSize | — | `public bool IsProductListEntryCompatibleSize ( int productEntry )` |
| Method | IsSameAs | — | `public bool IsSameAs ( FabricationPart part , IList < FabricationPartCompareType > ignoreFields )` |
| Method | OptimizeLengths | — | `public static ISet < ElementId > OptimizeLengths ( Document document , ISet < ElementId > partIds )` |
| Method | PlaceAsTap | — | `public static void PlaceAsTap ( Document document , Connector tapPartConnector , Connector hostPartConnector , double distance , double axisRotation , double secondaryAxisRotation )` |
| Method | PlaceFittingAsCutIn | — | `public static bool PlaceFittingAsCutIn ( Document document , ElementId straightId , ElementId fittingId , XYZ position , Connector fittingConnector , double axisRotation )` |
| Method | RemovePartCustomData | — | `public bool RemovePartCustomData ( int customId )` |
| Method | Reposition | — | `public static void Reposition ( Document document , ElementId partId )` |
| Method | RotateConnectedPartByConnector | — | `public static void RotateConnectedPartByConnector ( Document document , Connector connector , double axisRotationBy )` |
| Method | RotateConnectedTap | — | `public static void RotateConnectedTap ( Document document , FabricationPart tap , double primaryAxisRotateBy , double secondaryAxisRotateBy )` |
| Method | SaveAsFabricationJob | — | `public static ISet < ElementId > SaveAsFabricationJob ( Document document , ISet < ElementId > ids , string filename , FabricationSaveJobOptions saveOptions )` |
| Method | SetCalculatedDimensionValue | — | `public void SetCalculatedDimensionValue ( FabricationDimensionDefinition dim , string value )` |
| Method | SetDimensionValue | — | `public void SetDimensionValue ( FabricationDimensionDefinition dim , double newValue )` |
| Method | SetPartCustomDataInteger | — | `public void SetPartCustomDataInteger ( int customId , int value )` |
| Method | SetPartCustomDataReal | — | `public void SetPartCustomDataReal ( int customId , double value )` |
| Method | SetPartCustomDataText | — | `public void SetPartCustomDataText ( int customId , string value )` |
| Method | SetPositionByEnd | — | `public void SetPositionByEnd ( Connector connector , XYZ position )` |
| Method | SplitStraight | — | `` |
| Method | SplitStraight(Document, ElementId, XYZ) | — | `public ElementId SplitStraight ( Document document , ElementId partId , XYZ position )` |
| Method | SplitStraight(XYZ) | — | `public ElementId SplitStraight ( XYZ position )` |
| Method | StretchAndFit | — | `public static FabricationPartFitResult StretchAndFit ( Document document , Connector stretchConnector , FabricationPartRouteEnd target , out ISet < ElementId > newPartIds )` |
| Property | Alias | — | `public string Alias { get ; }` |
| Property | BottomOfPartElevation | — | `public double BottomOfPartElevation { get ; }` |
| Property | CenterlineLength | — | `public double CenterlineLength { get ; }` |
| Property | ConnectorManager | — | `public ConnectorManager ConnectorManager { get ; }` |
| Property | CutType | — | `public int CutType { get ; }` |
| Property | DomainType | — | `public ConnectorDomainType DomainType { get ; }` |
| Property | DoubleWallMaterial | — | `public int DoubleWallMaterial { get ; }` |
| Property | DoubleWallMaterialArea | — | `public double DoubleWallMaterialArea { get ; }` |
| Property | DoubleWallMaterialThickness | — | `public double DoubleWallMaterialThickness { get ; }` |
| Property | FreeSize | — | `public string FreeSize { get ; }` |
| Property | GeometryChecksum | — | `public AssetPropertyUInt64 GeometryChecksum { get ; }` |
| Property | HangerRodKit | — | `public int HangerRodKit { get ; set ; }` |
| Property | HasDoubleWall | — | `public bool HasDoubleWall { get ; }` |
| Property | HasInsulation | — | `public bool HasInsulation { get ; }` |
| Property | HasLining | — | `public bool HasLining { get ; }` |
| Property | InsulationArea | — | `public double InsulationArea { get ; }` |
| Property | InsulationSpecification | — | `public int InsulationSpecification { get ; set ; }` |
| Property | InsulationThickness | — | `public double InsulationThickness { get ; }` |
| Property | InsulationType | — | `public string InsulationType { get ; }` |
| Property | IsBoughtOut | — | `public bool IsBoughtOut { get ; }` |
| Property | ItemCustomId | — | `public int ItemCustomId { get ; }` |
| Property | ItemNumber | — | `public string ItemNumber { get ; set ; }` |
| Property | LevelOffset | — | `public double LevelOffset { get ; }` |
| Property | LiningArea | — | `public double LiningArea { get ; }` |
| Property | LiningThickness | — | `public double LiningThickness { get ; }` |
| Property | LiningType | — | `public string LiningType { get ; }` |
| Property | Material | — | `public int Material { get ; set ; }` |
| Property | MaterialGauge | — | `public int MaterialGauge { get ; }` |
| Property | MaterialThickness | — | `public double MaterialThickness { get ; }` |
| Property | Notes | — | `public string Notes { get ; set ; }` |
| Property | Origin | — | `public XYZ Origin { get ; }` |
| Property | OverallSize | — | `public string OverallSize { get ; }` |
| Property | PartGuid | — | `public Guid PartGuid { get ; }` |
| Property | PartStatus | — | `public int PartStatus { get ; set ; }` |
| Property | ProductCode | — | `public string ProductCode { get ; }` |
| Property | ProductDataRange | — | `public string ProductDataRange { get ; }` |
| Property | ProductFinishDescription | — | `public string ProductFinishDescription { get ; }` |
| Property | ProductInstallType | — | `public string ProductInstallType { get ; }` |
| Property | ProductListEntry | — | `public int ProductListEntry { get ; set ; }` |
| Property | ProductLongDescription | — | `public string ProductLongDescription { get ; }` |
| Property | ProductMaterialDescription | — | `public string ProductMaterialDescription { get ; }` |
| Property | ProductName | — | `public string ProductName { get ; }` |
| Property | ProductOriginalEquipmentManufacture | — | `public string ProductOriginalEquipmentManufacture { get ; }` |
| Property | ProductShortDescription | — | `public string ProductShortDescription { get ; }` |
| Property | ProductSizeDescription | — | `public string ProductSizeDescription { get ; }` |
| Property | ProductSpecificationDescription | — | `public string ProductSpecificationDescription { get ; }` |
| Property | ServiceAbbreviation | — | `public string ServiceAbbreviation { get ; }` |
| Property | ServiceId | — | `public int ServiceId { get ; set ; }` |
| Property | ServiceName | — | `public string ServiceName { get ; }` |
| Property | ServiceType | — | `public int ServiceType { get ; }` |
| Property | SheetMetalArea | — | `public double SheetMetalArea { get ; }` |
| Property | Size | — | `public string Size { get ; }` |
| Property | Slope | — | `public double Slope { get ; }` |
| Property | Specification | — | `public int Specification { get ; set ; }` |
| Property | SpoolName | — | `public string SpoolName { get ; set ; }` |
| Property | TopOfPartElevation | — | `public double TopOfPartElevation { get ; }` |
| Property | ValidationStatus | — | `public ValidationStatus ValidationStatus { get ; }` |
| Property | Vendor | — | `public string Vendor { get ; }` |
| Property | VendorCode | — | `public string VendorCode { get ; }` |
| Property | Weight | — | `public double Weight { get ; }` |