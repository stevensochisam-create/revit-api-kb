---
type: ElectricalAnalyticalNode
namespace: Autodesk.Revit.DB.Electrical
version: 2026
members: 11
tags: [revit-api, class]
---

# ElectricalAnalyticalNode

`Autodesk.Revit.DB.Electrical.ElectricalAnalyticalNode` · Revit 2026 · 11 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanConnectToUpstreamNode | — | `public bool CanConnectToUpstreamNode ( ElementId upstreamNodeId )` |
| Method | CanDisconnectFromUpstreamNode | — | `public bool CanDisconnectFromUpstreamNode ( ElementId upstreamNodeId )` |
| Method | ConnectToUpstreamNode | — | `public void ConnectToUpstreamNode ( ElementId upstreamNodeId )` |
| Method | Create | — | `public static ElectricalAnalyticalNode Create ( Document document , ElectricalAnalyticalNodeType type , string name )` |
| Method | DisconnectFromUpstreamNode | — | `public void DisconnectFromUpstreamNode ( ElementId upstreamNodeId )` |
| Method | GetAllDownstreamLoadIds | — | `public ISet < ElementId > GetAllDownstreamLoadIds ()` |
| Method | GetAnalyticalPropertyData | — | `public AnalyticalDistributionNodePropertyData GetAnalyticalPropertyData ()` |
| Method | GetDownstreamNodeIds | — | `public IList < ElementId > GetDownstreamNodeIds ()` |
| Method | GetUpstreamNodeIds | — | `public IList < ElementId > GetUpstreamNodeIds ()` |
| Property | NodeType | — | `public ElectricalAnalyticalNodeType NodeType { get ; }` |
| Property | TotalLoad | — | `public double TotalLoad { get ; }` |