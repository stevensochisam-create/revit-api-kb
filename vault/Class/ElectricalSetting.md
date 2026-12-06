---
type: ElectricalSetting
namespace: Autodesk.Revit.DB.Electrical
version: 2026
members: 26
tags: [revit-api, class]
---

# ElectricalSetting

`Autodesk.Revit.DB.Electrical.ElectricalSetting` · Revit 2026 · 26 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddDistributionSysType | — | `public DistributionSysType AddDistributionSysType ( string name , ElectricalPhase phase , ElectricalPhaseConfiguration phaseConfig , int numWire , VoltageType volLineToLine , VoltageType volLineToGround )` |
| Method | AddVoltageType | — | `public VoltageType AddVoltageType ( string name , double actualValue , double minValue , double maxValue )` |
| Method | AddWireMaterialType | — | `[ ObsoleteAttribute ("AddWireMaterialType is deprecated in Revit 2026 and will be removed in a future version of Revit. Please use ConductorMaterial.Create() instead.")] public WireMaterialType AddWireMaterialType ( stri` |
| Method | AddWireType | — | `[ ObsoleteAttribute (" AddWireType is deprecated in Revit 2026 and will be removed in a future version of Revit. Please use WireType.Duplicate() instead. WireMaterialType object can no longer set to the WireType, use pro` |
| Method | GetCircuitNamingSchemeSettings | — | `public static CircuitNamingSchemeSettings GetCircuitNamingSchemeSettings ( Document cda )` |
| Method | GetElectricalSettings | — | `public static ElectricalSetting GetElectricalSettings ( Document document )` |
| Method | GetSpecificFittingAngleStatus | — | `public bool GetSpecificFittingAngleStatus ( double angle )` |
| Method | GetSpecificFittingAngles | — | `public IList < double > GetSpecificFittingAngles ()` |
| Method | IsValidSpecificFittingAngle | — | `public bool IsValidSpecificFittingAngle ( double angle )` |
| Method | RemoveDistributionSysType | — | `public void RemoveDistributionSysType ( DistributionSysType distributionSysType )` |
| Method | RemoveVoltageType | — | `public void RemoveVoltageType ( VoltageType voltageType )` |
| Method | RemoveWireMaterialType | — | `[ ObsoleteAttribute ("RemoveWireMaterialType is deprecated in Revit 2026 and will be removed in a future version of Revit. Please use Document.Delete() instead.")] public void RemoveWireMaterialType ( WireMaterialType ma` |
| Method | RemoveWireType | — | `public void RemoveWireType ( WireType wireType )` |
| Method | SetSpecificFittingAngleStatus | — | `public void SetSpecificFittingAngleStatus ( double angle , bool bStatus )` |
| Property | CircuitLoadCalculationMethod | — | `public CircuitLoadCalculationMethod CircuitLoadCalculationMethod { get ; set ; }` |
| Property | CircuitNamePhaseA | — | `public string CircuitNamePhaseA { get ; set ; }` |
| Property | CircuitNamePhaseB | — | `public string CircuitNamePhaseB { get ; set ; }` |
| Property | CircuitNamePhaseC | — | `public string CircuitNamePhaseC { get ; set ; }` |
| Property | CircuitPathOffset | — | `public double CircuitPathOffset { get ; set ; }` |
| Property | CircuitRating | — | `public double CircuitRating { get ; set ; }` |
| Property | CircuitSequence | — | `public CircuitSequence CircuitSequence { get ; set ; }` |
| Property | DistributionSysTypes | — | `public DistributionSysTypeSet DistributionSysTypes { get ; }` |
| Property | VoltageTypes | — | `public VoltageTypeSet VoltageTypes { get ; }` |
| Property | WireConduitTypes | — | `public WireConduitTypeSet WireConduitTypes { get ; }` |
| Property | WireMaterialTypes | — | `[ ObsoleteAttribute ("Property WireMaterialTypes is deprecated in Revit 2026 and will be removed in a future version of Revit. Please use ConductorMaterial.GetConductorMaterialIds() instead.")] public WireMaterialTypeSet` |
| Property | WireTypes | — | `public WireTypeSet WireTypes { get ; }` |