---
type: Wire
namespace: Autodesk.Revit.DB.Electrical
version: 2026
members: 15
tags: [revit-api, class]
---

# Wire

`Autodesk.Revit.DB.Electrical.Wire` · Revit 2026 · 15 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AppendVertex | — | `public void AppendVertex ( XYZ vertexPoint )` |
| Method | AreVertexPointsValid | — | `public static bool AreVertexPointsValid ( IList < XYZ > vertexPoints , Connector startConnector , Connector endConnector )` |
| Method | ConnectTo | — | `public void ConnectTo ( Connector startConnectorTo , Connector endConnectorTo )` |
| Method | Create | — | `public static Wire Create ( Document document , ElementId wireTypeId , ElementId viewId , WiringType wiringType , IList < XYZ > vertexPoints , Connector startConnectorTo , Connector endConnectorTo )` |
| Method | GetMEPSystems | — | `public IList < ElementId > GetMEPSystems ()` |
| Method | GetVertex | — | `public XYZ GetVertex ( int index )` |
| Method | InsertVertex | — | `public void InsertVertex ( int index , XYZ vertexPoint )` |
| Method | IsVertexPointValid | — | `public bool IsVertexPointValid ( XYZ vertexPoint )` |
| Method | RemoveVertex | — | `public void RemoveVertex ( int index )` |
| Method | SetVertex | — | `public void SetVertex ( int index , XYZ vertexPoint )` |
| Property | GroundConductorNum | — | `public int GroundConductorNum { get ; set ; }` |
| Property | HotConductorNum | — | `public int HotConductorNum { get ; set ; }` |
| Property | NeutralConductorNum | — | `public int NeutralConductorNum { get ; set ; }` |
| Property | NumberOfVertices | — | `public int NumberOfVertices { get ; }` |
| Property | WiringType | — | `public WiringType WiringType { get ; set ; }` |