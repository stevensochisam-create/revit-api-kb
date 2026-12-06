---
type: Zone
namespace: Autodesk.Revit.DB.Mechanical
version: 2026
members: 24
tags: [revit-api, class]
---

# Zone

`Autodesk.Revit.DB.Mechanical.Zone` · Revit 2026 · 24 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddSpaces | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a future version of Revit. Please use the GenericZone object instead.")] public bool AddSpaces ( SpaceSet spaces )` |
| Method | CreateAreaBasedLoad | — | `public static Zone CreateAreaBasedLoad ( Document doc , string name , ElementId levelId , ElementId phaseId )` |
| Method | GetDomainData | — | `public ZoneElementDomainData GetDomainData ()` |
| Method | RemoveSpaces | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a future version of Revit. Please use the GenericZone object instead.")] public bool RemoveSpaces ( SpaceSet spaces )` |
| Property | Area | — | `public double Area { get ; }` |
| Property | Boundary | — | `public CurveArray Boundary { get ; }` |
| Property | CalculatedCoolingLoad | — | `[ ObsoleteAttribute ("This property is deprecated in Revit 2026 and may be removed in a future version of Revit. Please use the GenericZone and SystemZoneData objects instead.")] public double CalculatedCoolingLoad { get` |
| Property | CalculatedHeatingLoad | — | `[ ObsoleteAttribute ("This property is deprecated in Revit 2026 and may be removed in a future version of Revit. Please use the GenericZone and SystemZoneData objects instead.")] public double CalculatedHeatingLoad { get` |
| Property | CalculatedSupplyAirflow | — | `[ ObsoleteAttribute ("This property is deprecated in Revit 2026 and may be removed in a future version of Revit. Please use the GenericZone and SystemZoneData objects instead.")] public double CalculatedSupplyAirflow { g` |
| Property | CoolingAirTemperature | — | `[ ObsoleteAttribute ("This property is deprecated in Revit 2026 and may be removed in a future version of Revit. Please use the GenericZone and SystemZoneElementType objects instead.")] public double CoolingAirTemperatur` |
| Property | CoolingSetPoint | — | `[ ObsoleteAttribute ("This property is deprecated in Revit 2026 and may be removed in a future version of Revit. Please use the GenericZone and SystemZoneElementType objects instead.")] public double CoolingSetPoint { ge` |
| Property | DehumidificationSetPoint | — | `[ ObsoleteAttribute ("This property is deprecated in Revit 2026 and may be removed in a future version of Revit. Please use the GenericZone and SystemZoneElementType objects instead.")] public double DehumidificationSetP` |
| Property | GrossArea | — | `[ ObsoleteAttribute ("This property is deprecated in Revit 2026 and may be removed in a future version of Revit. Please use the GenericZone object and their properties instead.")] public double GrossArea { get ; }` |
| Property | GrossVolume | — | `[ ObsoleteAttribute ("This property is deprecated in Revit 2026 and may be removed in a future version of Revit. Please use the GenericZone object and their properties instead.")] public double GrossVolume { get ; }` |
| Property | HeatingAirTemperature | — | `[ ObsoleteAttribute ("This property is deprecated in Revit 2026 and may be removed in a future version of Revit. Please use the GenericZone and SystemZoneElementType objects instead.")] public double HeatingAirTemperatur` |
| Property | HeatingSetPoint | — | `[ ObsoleteAttribute ("This property is deprecated in Revit 2026 and may be removed in a future version of Revit. Please use the GenericZone and SystemZoneElementType objects instead.")] public double HeatingSetPoint { ge` |
| Property | HumidificationSetPoint | — | `[ ObsoleteAttribute ("This property is deprecated in Revit 2026 and may be removed in a future version of Revit. Please use the GenericZone and SystemZoneElementType objects instead.")] public double HumidificationSetPoi` |
| Property | IsDefaultZone | — | `[ ObsoleteAttribute ("This property is deprecated in Revit 2026 and may be removed in a future version of Revit. Please use the GenericZone object and their properties instead.")] public bool IsDefaultZone { get ; set ; ` |
| Property | Name | — | `public override string Name { set ; }` |
| Property | Perimeter | — | `[ ObsoleteAttribute ("This property is deprecated in Revit 2026 and may be removed in a future version of Revit. Please use the GenericZone object and their properties instead.")] public double Perimeter { get ; }` |
| Property | Phase | — | `public Phase Phase { get ; }` |
| Property | ServiceType | — | `[ ObsoleteAttribute ("This property is deprecated in Revit 2026 and may be removed in a future version of Revit. Please use the GenericZone object and their properties instead.")] public ServiceType ServiceType { get ; s` |
| Property | Spaces | — | `public SpaceSet Spaces { get ; }` |
| Property | Volume | — | `[ ObsoleteAttribute ("This property is deprecated in Revit 2026 and may be removed in a future version of Revit. Please use the GenericZone object and their properties instead.")] public double Volume { get ; }` |