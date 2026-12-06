---
type: StructuralAsset
namespace: Autodesk.Revit.DB
version: 2026
members: 36
tags: [revit-api, class]
---

# StructuralAsset

`Autodesk.Revit.DB.StructuralAsset` · Revit 2026 · 36 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | StructuralAsset | — | `public StructuralAsset ( string name , StructuralAssetClass structuralAssetClass )` |
| Method | Copy | — | `public StructuralAsset Copy ()` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | Equals | — | `` |
| Method | Equals(StructuralAsset) | — | `public bool Equals ( StructuralAsset other )` |
| Method | SetPoissonRatio | — | `public void SetPoissonRatio ( double poissonRatio )` |
| Method | SetShearModulus | — | `public void SetShearModulus ( double shearModulus )` |
| Method | SetThermalExpansionCoefficient | — | `public void SetThermalExpansionCoefficient ( double thermalExpCoeff )` |
| Method | SetYoungModulus | — | `public void SetYoungModulus ( double youngModulus )` |
| Property | Behavior | — | `public StructuralBehavior Behavior { get ; set ; }` |
| Property | ConcreteBendingReinforcement | — | `public double ConcreteBendingReinforcement { get ; set ; }` |
| Property | ConcreteCompression | — | `public double ConcreteCompression { get ; set ; }` |
| Property | ConcreteShearReinforcement | — | `public double ConcreteShearReinforcement { get ; set ; }` |
| Property | ConcreteShearStrengthReduction | — | `public double ConcreteShearStrengthReduction { get ; set ; }` |
| Property | Density | — | `public double Density { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | Lightweight | — | `public bool Lightweight { get ; set ; }` |
| Property | MetalReductionFactor | — | `public double MetalReductionFactor { get ; set ; }` |
| Property | MetalResistanceCalculationStrength | — | `public double MetalResistanceCalculationStrength { get ; set ; }` |
| Property | MetalThermallyTreated | — | `public bool MetalThermallyTreated { get ; set ; }` |
| Property | MinimumTensileStrength | — | `public double MinimumTensileStrength { get ; set ; }` |
| Property | MinimumYieldStress | — | `public double MinimumYieldStress { get ; set ; }` |
| Property | Name | — | `public string Name { get ; set ; }` |
| Property | PoissonRatio | — | `public XYZ PoissonRatio { get ; set ; }` |
| Property | ShearModulus | — | `public XYZ ShearModulus { get ; set ; }` |
| Property | StructuralAssetClass | — | `public StructuralAssetClass StructuralAssetClass { get ; }` |
| Property | SubClass | — | `public string SubClass { get ; set ; }` |
| Property | ThermalExpansionCoefficient | — | `public XYZ ThermalExpansionCoefficient { get ; set ; }` |
| Property | WoodBendingStrength | — | `public double WoodBendingStrength { get ; set ; }` |
| Property | WoodGrade | — | `public string WoodGrade { get ; set ; }` |
| Property | WoodParallelCompressionStrength | — | `public double WoodParallelCompressionStrength { get ; set ; }` |
| Property | WoodParallelShearStrength | — | `public double WoodParallelShearStrength { get ; set ; }` |
| Property | WoodPerpendicularCompressionStrength | — | `public double WoodPerpendicularCompressionStrength { get ; set ; }` |
| Property | WoodPerpendicularShearStrength | — | `public double WoodPerpendicularShearStrength { get ; set ; }` |
| Property | WoodSpecies | — | `public string WoodSpecies { get ; set ; }` |
| Property | YoungModulus | — | `public XYZ YoungModulus { get ; set ; }` |