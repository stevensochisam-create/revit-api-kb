---
type: DrawContext
namespace: Autodesk.Revit.DB.DirectContext3D
version: 2026
members: 11
tags: [revit-api, class]
---

# DrawContext

`Autodesk.Revit.DB.DirectContext3D.DrawContext` · Revit 2026 · 11 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | FlushBuffer | — | `public static void FlushBuffer ( VertexBuffer vertexBuffer , int vertexCount , IndexBuffer indexBuffer , int indexCount , VertexFormat vertexFormat , EffectInstance effectInstance , PrimitiveType primitiveType , int star` |
| Method | GetCamera | — | `public static Camera GetCamera ()` |
| Method | GetClipPlanes | — | `public static IList < ClipPlane > GetClipPlanes ()` |
| Method | GetClipRectangle | — | `public static Rectangle GetClipRectangle ()` |
| Method | GetOverrideColor | — | `public static bool GetOverrideColor ( out Color color )` |
| Method | GetOverrideTransparency | — | `public static bool GetOverrideTransparency ( out double transparency )` |
| Method | GetViewRectangle | — | `public static Rectangle GetViewRectangle ()` |
| Method | IsAvailable | — | `public static bool IsAvailable ()` |
| Method | IsInterrupted | — | `public static bool IsInterrupted ()` |
| Method | IsTransparentPass | — | `public static bool IsTransparentPass ()` |
| Method | SetWorldTransform | — | `public static void SetWorldTransform ( Transform trf )` |