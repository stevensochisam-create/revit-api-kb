---
type: MEPAnalyticalConnection
namespace: Autodesk.Revit.DB
version: 2026
members: 4
tags: [revit-api, class]
---

# MEPAnalyticalConnection

`Autodesk.Revit.DB.MEPAnalyticalConnection` · Revit 2026 · 4 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanSupportAnalyticalConnection | — | `public static bool CanSupportAnalyticalConnection ( Connector connector )` |
| Method | Create | — | `public static MEPAnalyticalConnection Create ( Document doc , ElementId typeId , Connector startConnector , Connector endConnector )` |
| Method | CreateMultipleConnections | — | `public static ISet < ElementId > CreateMultipleConnections ( Document doc , ElementId typeId , IList < Connector > equipmentOpenConnectors , IList < ElementId > curveIdsToConnect )` |
| Method | GetFlow | — | `public double GetFlow ()` |