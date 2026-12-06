---
type: Mesh
namespace: Autodesk.Revit.DB
version: 2026
members: 11
tags: [revit-api, class]
---

# Mesh

`Autodesk.Revit.DB.Mesh` · Revit 2026 · 11 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | ComputeSurfaceArea | — | `public double ComputeSurfaceArea ()` |
| Method | GetNormal | — | `public XYZ GetNormal ( int idx )` |
| Method | GetNormals | — | `public IList < XYZ > GetNormals ()` |
| Property | DistributionOfNormals | — | `public DistributionOfNormals DistributionOfNormals { get ; }` |
| Property | IsClosed | — | `public bool IsClosed { get ; }` |
| Property | MaterialElementId | — | `public ElementId MaterialElementId { get ; }` |
| Property | NumTriangles | — | `public int NumTriangles { get ; }` |
| Property | NumberOfNormals | — | `public int NumberOfNormals { get ; }` |
| Property | Transformed | — | `public Mesh this [ Transform transform ] { get ; }` |
| Property | Triangle | — | `public MeshTriangle this [ int idx ] { get ; }` |
| Property | Vertices | — | `public IList < XYZ > Vertices { get ; }` |