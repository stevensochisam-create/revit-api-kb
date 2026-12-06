---
type: FabricationConfiguration
namespace: Autodesk.Revit.DB
version: 2026
members: 72
tags: [revit-api, class]
---

# FabricationConfiguration

`Autodesk.Revit.DB.FabricationConfiguration` · Revit 2026 · 72 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AncillaryExists | — | `public bool AncillaryExists ( int ancillaryId )` |
| Method | AreItemFilesLoaded | — | `public bool AreItemFilesLoaded ( IList < FabricationItemFile > itemFiles )` |
| Method | CanBeSwapped | — | `public bool CanBeSwapped ()` |
| Method | CanUnloadItemFiles | — | `public bool CanUnloadItemFiles ( IList < FabricationItemFile > itemFiles )` |
| Method | CheckConnectionsForAllFabricationParts | — | `public int CheckConnectionsForAllFabricationParts ()` |
| Method | CustomDataExists | — | `public bool CustomDataExists ( int customDataId )` |
| Method | DamperExists | — | `public bool DamperExists ( int damperId )` |
| Method | GetAllDampers | — | `public IList < int > GetAllDampers ()` |
| Method | GetAllFabricationConnectorDefinitions | — | `public IList < int > GetAllFabricationConnectorDefinitions ( ConnectorDomainType domain , ConnectorProfileType shape )` |
| Method | GetAllInsulationSpecifications | — | `public IList < int > GetAllInsulationSpecifications ( FabricationPart pFabPart )` |
| Method | GetAllLoadedItemFiles | — | `public IList < FabricationItemFile > GetAllLoadedItemFiles ()` |
| Method | GetAllLoadedServices | — | `public IList < FabricationService > GetAllLoadedServices ()` |
| Method | GetAllMaterials | — | `public IList < int > GetAllMaterials ( FabricationPart part )` |
| Method | GetAllPartCustomData | — | `public IList < int > GetAllPartCustomData ()` |
| Method | GetAllPartStatuses | — | `public IList < int > GetAllPartStatuses ()` |
| Method | GetAllServices | — | `public IList < FabricationService > GetAllServices ()` |
| Method | GetAllSpecifications | — | `public IList < int > GetAllSpecifications ( FabricationPart part )` |
| Method | GetAllUsedItemFiles | — | `public IList < FabricationItemFile > GetAllUsedItemFiles ()` |
| Method | GetAllUsedServices | — | `public IList < FabricationService > GetAllUsedServices ()` |
| Method | GetAncillaries | — | `public IList < int > GetAncillaries ( FabricationAncillaryType type , bool includeKits , bool filterKits )` |
| Method | GetAncillaryGroup | — | `public string GetAncillaryGroup ( int ancillaryId )` |
| Method | GetAncillaryGroupName | — | `public string GetAncillaryGroupName ( int ancillaryId )` |
| Method | GetAncillaryName | — | `public string GetAncillaryName ( int ancillaryId )` |
| Method | GetDamperName | — | `public string GetDamperName ( int damperId )` |
| Method | GetFabricationConfiguration | — | `public static FabricationConfiguration GetFabricationConfiguration ( Document document )` |
| Method | GetFabricationConfigurationInfo | — | `public FabricationConfigurationInfo GetFabricationConfigurationInfo ()` |
| Method | GetFabricationConnectorDomain | — | `public ConnectorDomainType GetFabricationConnectorDomain ( int fabricationConnectorId )` |
| Method | GetFabricationConnectorGroup | — | `public string GetFabricationConnectorGroup ( int fabricationConnectorId )` |
| Method | GetFabricationConnectorName | — | `public string GetFabricationConnectorName ( int fabricationConnectorId )` |
| Method | GetFabricationConnectorShape | — | `public ConnectorProfileType GetFabricationConnectorShape ( int fabricationConnectorId )` |
| Method | GetInsulationSpecificationAbbreviation | — | `public string GetInsulationSpecificationAbbreviation ( int insulationSpecificationId )` |
| Method | GetInsulationSpecificationGroup | — | `public string GetInsulationSpecificationGroup ( int specId )` |
| Method | GetInsulationSpecificationName | — | `public string GetInsulationSpecificationName ( int specId )` |
| Method | GetItemFolders | — | `public IList < FabricationItemFolder > GetItemFolders ()` |
| Method | GetMaterialAbbreviation | — | `public string GetMaterialAbbreviation ( int materialId )` |
| Method | GetMaterialByGUID | — | `public int GetMaterialByGUID ( Guid materialGUID )` |
| Method | GetMaterialGUID | — | `public Guid GetMaterialGUID ( int materialId )` |
| Method | GetMaterialGaugeByGUID | — | `public int GetMaterialGaugeByGUID ( Guid gaugeGUID , int materialId )` |
| Method | GetMaterialGaugeGUID | — | `public Guid GetMaterialGaugeGUID ( int materialId , int gaugeId )` |
| Method | GetMaterialGroup | — | `public string GetMaterialGroup ( int materialId )` |
| Method | GetMaterialName | — | `public string GetMaterialName ( int materialId )` |
| Method | GetPartCustomDataName | — | `public string GetPartCustomDataName ( int customDataId )` |
| Method | GetPartCustomDataType | — | `public FabricationCustomDataType GetPartCustomDataType ( int customDataId )` |
| Method | GetPartStatusDescription | — | `public string GetPartStatusDescription ( int statusId )` |
| Method | GetProfile | — | `public string GetProfile ()` |
| Method | GetService | — | `public FabricationService GetService ( int serviceId )` |
| Method | GetServiceByGUID | — | `public int GetServiceByGUID ( Guid serviceGUID )` |
| Method | GetServiceGUID | — | `public Guid GetServiceGUID ( int serviceId )` |
| Method | GetServiceTypeName | — | `public string GetServiceTypeName ( int serviceTypeId )` |
| Method | GetSpecificationAbbreviation | — | `public string GetSpecificationAbbreviation ( int specificationId )` |
| Method | GetSpecificationByGUID | — | `public int GetSpecificationByGUID ( Guid specificationGUID )` |
| Method | GetSpecificationGUID | — | `public Guid GetSpecificationGUID ( int specificationId )` |
| Method | GetSpecificationGroup | — | `public string GetSpecificationGroup ( int specId )` |
| Method | GetSpecificationName | — | `public string GetSpecificationName ( int specId )` |
| Method | GetUpdatedStraightsFromValidateConnections | — | `public ISet < ElementId > GetUpdatedStraightsFromValidateConnections ()` |
| Method | HasValidConfiguration | — | `public bool HasValidConfiguration ()` |
| Method | IsAncillaryKit | — | `public bool IsAncillaryKit ( int ancillaryId )` |
| Method | LoadItemFiles | — | `public IList < FabricationItemFile > LoadItemFiles ( IList < FabricationItemFile > itemFiles )` |
| Method | LoadServices | — | `public IList < int > LoadServices ( IList < int > serviceIds )` |
| Method | LocateFabricationConnector | — | `public int LocateFabricationConnector ( string group , string name , ConnectorDomainType domain , ConnectorProfileType shape )` |
| Method | LocateInsulationSpecification | — | `public int LocateInsulationSpecification ( string group , string name )` |
| Method | LocateMaterial | — | `public int LocateMaterial ( string group , string name )` |
| Method | LocateSpecification | — | `public int LocateSpecification ( string group , string name )` |
| Method | PostReviewableWarningsForBadConnections | — | `public void PostReviewableWarningsForBadConnections ( ConnectionValidationInfo info )` |
| Method | ReloadConfiguration | — | `public ConfigurationReloadInfo ReloadConfiguration ()` |
| Method | SetConfiguration | — | `` |
| Method | SetConfiguration(FabricationConfigurationInfo) | — | `public void SetConfiguration ( FabricationConfigurationInfo fabricationConfigurationInfo )` |
| Method | SetConfiguration(FabricationConfigurationInfo, String) | — | `public void SetConfiguration ( FabricationConfigurationInfo fabricationConfigurationInfo , string profile )` |
| Method | SetServicesToLoad | — | `public bool SetServicesToLoad ( IList < int > serviceIds )` |
| Method | UnloadItemFiles | — | `public void UnloadItemFiles ( IList < FabricationItemFile > itemFiles )` |
| Method | UnloadServices | — | `public void UnloadServices ( IList < int > serviceIds )` |
| Method | ValidateConnectionsForAllFabricationParts | — | `public ConnectionValidationInfo ValidateConnectionsForAllFabricationParts ( bool updateGapForStraights )` |