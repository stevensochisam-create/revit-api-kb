---
type: ElectricalSystem
namespace: Autodesk.Revit.DB.Electrical
version: 2026
members: 67
tags: [revit-api, class]
---

# ElectricalSystem

`Autodesk.Revit.DB.Electrical.ElectricalSystem` · Revit 2026 · 67 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddToCircuit | — | `public bool AddToCircuit ( ElementSet components )` |
| Method | Create | — | `` |
| Method | Create(Connector, ElectricalSystemType) | — | `public static ElectricalSystem Create ( Connector connector , ElectricalSystemType elecSysType )` |
| Method | Create(Document, IList<ElementId>, ElectricalSystemType) | — | `public static ElectricalSystem Create ( Document document , IList < ElementId > electComponents , ElectricalSystemType elecSysType )` |
| Method | DisconnectPanel | — | `public void DisconnectPanel ()` |
| Method | GetCircuitPath | — | `public IList < XYZ > GetCircuitPath ()` |
| Method | IsCircuitPathValid | — | `public bool IsCircuitPathValid ( IList < XYZ > nodes )` |
| Method | NewWires | — | `public WireSet NewWires ( View view , WiringType wiringType )` |
| Method | RemoveFromCircuit | — | `public void RemoveFromCircuit ( ElementSet components )` |
| Method | SelectPanel | — | `public void SelectPanel ( FamilyInstance panel )` |
| Method | SetCircuitPath | — | `public void SetCircuitPath ( IList < XYZ > nodes )` |
| Property | ApparentCurrent | — | `public double ApparentCurrent { get ; }` |
| Property | ApparentCurrentPhaseA | — | `public double ApparentCurrentPhaseA { get ; }` |
| Property | ApparentCurrentPhaseB | — | `public double ApparentCurrentPhaseB { get ; }` |
| Property | ApparentCurrentPhaseC | — | `public double ApparentCurrentPhaseC { get ; }` |
| Property | ApparentLoad | — | `public double ApparentLoad { get ; }` |
| Property | ApparentLoadPhaseA | — | `public double ApparentLoadPhaseA { get ; }` |
| Property | ApparentLoadPhaseB | — | `public double ApparentLoadPhaseB { get ; }` |
| Property | ApparentLoadPhaseC | — | `public double ApparentLoadPhaseC { get ; }` |
| Property | BalancedLoad | — | `public bool BalancedLoad { get ; }` |
| Property | CableSize | — | `public ElementId CableSize { get ; set ; }` |
| Property | CableType | — | `public ElementId CableType { get ; set ; }` |
| Property | CircuitConnectionType | — | `public CircuitConnectionType CircuitConnectionType { get ; set ; }` |
| Property | CircuitNamingIndex | — | `public int CircuitNamingIndex { get ; }` |
| Property | CircuitNumber | — | `public string CircuitNumber { get ; }` |
| Property | CircuitPathMode | — | `public ElectricalCircuitPathMode CircuitPathMode { get ; set ; }` |
| Property | CircuitType | — | `public CircuitType CircuitType { get ; }` |
| Property | Frame | — | `public double Frame { get ; set ; }` |
| Property | GroundConductorSize | — | `public ElementId GroundConductorSize { get ; }` |
| Property | GroundConductorsNumber | — | `public int GroundConductorsNumber { get ; }` |
| Property | HasCustomCircuitPath | — | `public bool HasCustomCircuitPath { get ; }` |
| Property | HasPathOffset | — | `public bool HasPathOffset { get ; }` |
| Property | HotConductorSize | — | `public ElementId HotConductorSize { get ; }` |
| Property | HotConductorsNumber | — | `public int HotConductorsNumber { get ; }` |
| Property | IsBasePanelFeedThroughLugsOccupied | — | `public bool IsBasePanelFeedThroughLugsOccupied { get ; }` |
| Property | Length | — | `public double Length { get ; }` |
| Property | LoadClassificationAbbreviations | — | `public string LoadClassificationAbbreviations { get ; }` |
| Property | LoadClassifications | — | `public string LoadClassifications { get ; }` |
| Property | LoadName | — | `public string LoadName { get ; set ; }` |
| Property | NeutralConductorSize | — | `public ElementId NeutralConductorSize { get ; }` |
| Property | NeutralConductorsNumber | — | `public int NeutralConductorsNumber { get ; }` |
| Property | OtherConductorSize | — | `public ElementId OtherConductorSize { get ; }` |
| Property | OtherConductorsNumber | — | `public int OtherConductorsNumber { get ; }` |
| Property | PanelName | — | `public string PanelName { get ; }` |
| Property | PathOffset | — | `public double PathOffset { get ; set ; }` |
| Property | PhaseLabel | — | `public string PhaseLabel { get ; }` |
| Property | PolesNumber | — | `public int PolesNumber { get ; }` |
| Property | PowerFactor | — | `public double PowerFactor { get ; }` |
| Property | PowerFactorState | — | `public PowerFactorStateType PowerFactorState { get ; }` |
| Property | Rating | — | `public double Rating { get ; set ; }` |
| Property | RunsNumber | — | `public int RunsNumber { get ; }` |
| Property | SlotIndex | — | `public string SlotIndex { get ; }` |
| Property | StartSlot | — | `public int StartSlot { get ; }` |
| Property | SystemType | — | `public ElectricalSystemType SystemType { get ; }` |
| Property | TrueCurrent | — | `public double TrueCurrent { get ; }` |
| Property | TrueCurrentPhaseA | — | `public double TrueCurrentPhaseA { get ; }` |
| Property | TrueCurrentPhaseB | — | `public double TrueCurrentPhaseB { get ; }` |
| Property | TrueCurrentPhaseC | — | `public double TrueCurrentPhaseC { get ; }` |
| Property | TrueLoad | — | `public double TrueLoad { get ; set ; }` |
| Property | TrueLoadPhaseA | — | `public double TrueLoadPhaseA { get ; }` |
| Property | TrueLoadPhaseB | — | `public double TrueLoadPhaseB { get ; }` |
| Property | TrueLoadPhaseC | — | `public double TrueLoadPhaseC { get ; }` |
| Property | Voltage | — | `public double Voltage { get ; }` |
| Property | VoltageDrop | — | `[ ObsoleteAttribute ("This property is deprecated in Revit 2026 and may be removed in a future version of Revit. There is no replacement for this property because Revit no longer supports this.")] public double VoltageDr` |
| Property | Ways | — | `public int Ways { get ; }` |
| Property | WireSizeString | — | `[ ObsoleteAttribute ("This property is deprecated in Revit 2026 and may be removed in a future version of Revit. Please use CableSize instead. CableSize will be set on ElectricalSystem properly during document upgrade.")` |
| Property | WireType | — | `[ ObsoleteAttribute ("This property is deprecated in Revit 2026 and may be removed in a future version of Revit. Please use CableType instead. CableType will be set on ElectricalSystem properly during document upgrade.")` |