---
type: DesignToFabricationConverter
namespace: Autodesk.Revit.DB.Fabrication
version: 2026
members: 11
tags: [revit-api, class]
---

# DesignToFabricationConverter

`Autodesk.Revit.DB.Fabrication.DesignToFabricationConverter` · Revit 2026 · 11 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | DesignToFabricationConverter | — | `public DesignToFabricationConverter ( Document document )` |
| Method | Convert | — | `public DesignToFabricationConverterResult Convert ( ISet < ElementId > selection , int serviceId )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetConvertedFabricationParts | — | `public ISet < ElementId > GetConvertedFabricationParts ()` |
| Method | GetConvertedFabricationPartsWithInvalidConnections | — | `public IDictionary < ElementId , ElementId > GetConvertedFabricationPartsWithInvalidConnections ()` |
| Method | GetDesignElementAndFabricationPartsWithDifferentOffsets | — | `public IDictionary < ElementId , ISet < ElementId >> GetDesignElementAndFabricationPartsWithDifferentOffsets ()` |
| Method | GetDesignElementAndFabricationPartsWithOpenConnectors | — | `public IDictionary < ElementId , ISet < ElementId >> GetDesignElementAndFabricationPartsWithOpenConnectors ()` |
| Method | GetElementsWithOpenConnector | — | `public ISet < ElementId > GetElementsWithOpenConnector ()` |
| Method | GetPartialConvertFailureResults | — | `public IList < PartialFailureResults > GetPartialConvertFailureResults ()` |
| Method | SetMapForFamilySymbolToFabricationPartType | — | `public DesignToFabricationMappingResult SetMapForFamilySymbolToFabricationPartType ( IDictionary < ElementId , ElementId > typeMappings )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |