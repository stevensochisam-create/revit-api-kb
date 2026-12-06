---
type: MEPSystem
namespace: Autodesk.Revit.DB
version: 2026
members: 22
tags: [revit-api, class]
---

# MEPSystem

`Autodesk.Revit.DB.MEPSystem` · Revit 2026 · 22 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Add | — | `public virtual void Add ( ConnectorSet connectors )` |
| Method | DivideSystem | — | `public ICollection < ElementId > DivideSystem ( Document ADoc )` |
| Method | GetCriticalPathSectionNumbers | — | `public IList < int > GetCriticalPathSectionNumbers ()` |
| Method | GetPhysicalNetworksNumber | — | `public int GetPhysicalNetworksNumber ()` |
| Method | GetSectionByIndex | — | `public MEPSection GetSectionByIndex ( int index )` |
| Method | GetSectionByNumber | — | `public MEPSection GetSectionByNumber ( int sectionNumber )` |
| Method | IsSystemDividable | — | `public bool IsSystemDividable ()` |
| Method | Remove | — | `` |
| Method | Remove(ConnectorSet) | — | `public void Remove ( ConnectorSet connectors )` |
| Method | Remove(ICollection<ElementId>) | — | `public virtual void Remove ( ICollection < ElementId > elementIds )` |
| Property | BaseEquipment | — | `public FamilyInstance BaseEquipment { get ; }` |
| Property | BaseEquipmentConnector | — | `public Connector BaseEquipmentConnector { get ; }` |
| Property | ConnectorManager | — | `public ConnectorManager ConnectorManager { get ; }` |
| Property | Elements | — | `public ElementSet Elements { get ; }` |
| Property | HasDesignParts | — | `public bool HasDesignParts { get ; }` |
| Property | HasFabricationParts | — | `public bool HasFabricationParts { get ; }` |
| Property | HasPlaceholders | — | `public bool HasPlaceholders { get ; }` |
| Property | IsEmpty | — | `public bool IsEmpty { get ; }` |
| Property | IsMultipleNetwork | — | `public bool IsMultipleNetwork { get ; }` |
| Property | IsValid | — | `public bool IsValid { get ; }` |
| Property | PressureLossOfCriticalPath | — | `public double PressureLossOfCriticalPath { get ; }` |
| Property | SectionsCount | — | `public int SectionsCount { get ; }` |