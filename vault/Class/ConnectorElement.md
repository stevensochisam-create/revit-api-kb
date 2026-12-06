---
type: ConnectorElement
namespace: Autodesk.Revit.DB
version: 2026
members: 33
tags: [revit-api, class]
---

# ConnectorElement

`Autodesk.Revit.DB.ConnectorElement` · Revit 2026 · 33 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AssignAsPrimary | — | `public void AssignAsPrimary ()` |
| Method | ChangeHostReference | — | `` |
| Method | ChangeHostReference(Reference) | — | `public void ChangeHostReference ( Reference planarFace )` |
| Method | ChangeHostReference(Reference, Edge) | — | `public void ChangeHostReference ( Reference planarFace , Edge edge )` |
| Method | CreateCableTrayConnector | — | `` |
| Method | CreateCableTrayConnector(Document, Reference) | — | `public static ConnectorElement CreateCableTrayConnector ( Document document , Reference planarFace )` |
| Method | CreateCableTrayConnector(Document, Reference, Edge) | — | `public static ConnectorElement CreateCableTrayConnector ( Document document , Reference planarFace , Edge edge )` |
| Method | CreateConduitConnector | — | `` |
| Method | CreateConduitConnector(Document, Reference) | — | `public static ConnectorElement CreateConduitConnector ( Document document , Reference planarFace )` |
| Method | CreateConduitConnector(Document, Reference, Edge) | — | `public static ConnectorElement CreateConduitConnector ( Document document , Reference planarFace , Edge edge )` |
| Method | CreateDuctConnector | — | `` |
| Method | CreateDuctConnector(Document, DuctSystemType, ConnectorProfileType, Reference) | — | `public static ConnectorElement CreateDuctConnector ( Document document , DuctSystemType ductSystemType , ConnectorProfileType profileShape , Reference planarFace )` |
| Method | CreateDuctConnector(Document, DuctSystemType, ConnectorProfileType, Reference, Edge) | — | `public static ConnectorElement CreateDuctConnector ( Document document , DuctSystemType ductSystemType , ConnectorProfileType profileShape , Reference planarFace , Edge edge )` |
| Method | CreateElectricalConnector | — | `` |
| Method | CreateElectricalConnector(Document, ElectricalSystemType, Reference) | — | `public static ConnectorElement CreateElectricalConnector ( Document document , ElectricalSystemType electricalSystemType , Reference planarFace )` |
| Method | CreateElectricalConnector(Document, ElectricalSystemType, Reference, Edge) | — | `public static ConnectorElement CreateElectricalConnector ( Document document , ElectricalSystemType electricalSystemType , Reference planarFace , Edge edge )` |
| Method | CreatePipeConnector | — | `` |
| Method | CreatePipeConnector(Document, PipeSystemType, Reference) | — | `public static ConnectorElement CreatePipeConnector ( Document document , PipeSystemType pipeSystemType , Reference planarFace )` |
| Method | CreatePipeConnector(Document, PipeSystemType, Reference, Edge) | — | `public static ConnectorElement CreatePipeConnector ( Document document , PipeSystemType pipeSystemType , Reference planarFace , Edge edge )` |
| Method | FlipDirection | — | `public void FlipDirection ()` |
| Method | GetLinkedConnectorElement | — | `public ConnectorElement GetLinkedConnectorElement ()` |
| Method | IsSystemClassificationValid | — | `public bool IsSystemClassificationValid ( MEPSystemClassification systemClassification )` |
| Method | SetLinkedConnectorElement | — | `public void SetLinkedConnectorElement ( ConnectorElement otherConnector )` |
| Property | CoordinateSystem | — | `public virtual Transform CoordinateSystem { get ; }` |
| Property | Direction | — | `public XYZ Direction { get ; }` |
| Property | Domain | — | `public virtual Domain Domain { get ; }` |
| Property | Height | — | `public virtual double Height { get ; }` |
| Property | IsPrimary | — | `public bool IsPrimary { get ; }` |
| Property | Origin | — | `public virtual XYZ Origin { get ; }` |
| Property | Radius | — | `public virtual double Radius { get ; }` |
| Property | Shape | — | `public virtual ConnectorProfileType Shape { get ; }` |
| Property | SystemClassification | — | `public MEPSystemClassification SystemClassification { get ; set ; }` |
| Property | Width | — | `public virtual double Width { get ; }` |