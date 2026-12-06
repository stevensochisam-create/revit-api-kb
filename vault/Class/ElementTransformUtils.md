---
type: ElementTransformUtils
namespace: Autodesk.Revit.DB
version: 2026
members: 14
tags: [revit-api, class]
---

# ElementTransformUtils

`Autodesk.Revit.DB.ElementTransformUtils` · Revit 2026 · 14 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanMirrorElement | — | `public static bool CanMirrorElement ( Document ADoc , ElementId elemId )` |
| Method | CanMirrorElements | — | `public static bool CanMirrorElements ( Document ADoc , ICollection < ElementId > elemIds )` |
| Method | CopyElement | — | `public static ICollection < ElementId > CopyElement ( Document document , ElementId elementToCopy , XYZ translation )` |
| Method | CopyElements | — | `` |
| Method | CopyElements(Document, ICollection<ElementId>, Document, Transform, CopyPasteOptions) | — | `public static ICollection < ElementId > CopyElements ( Document sourceDocument , ICollection < ElementId > elementsToCopy , Document destinationDocument , Transform transform , CopyPasteOptions options )` |
| Method | CopyElements(Document, ICollection<ElementId>, XYZ) | — | `public static ICollection < ElementId > CopyElements ( Document document , ICollection < ElementId > elementsToCopy , XYZ translation )` |
| Method | CopyElements(View, ICollection<ElementId>, View, Transform, CopyPasteOptions) | — | `public static ICollection < ElementId > CopyElements ( View sourceView , ICollection < ElementId > elementsToCopy , View destinationView , Transform additionalTransform , CopyPasteOptions options )` |
| Method | GetTransformFromViewToView | — | `public static Transform GetTransformFromViewToView ( View sourceView , View destinationView )` |
| Method | MirrorElement | — | `public static void MirrorElement ( Document document , ElementId elementToMirror , Plane plane )` |
| Method | MirrorElements | — | `public static IList < ElementId > MirrorElements ( Document document , ICollection < ElementId > elementsToMirror , Plane plane , bool mirrorCopies )` |
| Method | MoveElement | — | `public static void MoveElement ( Document document , ElementId elementToMove , XYZ translation )` |
| Method | MoveElements | — | `public static void MoveElements ( Document document , ICollection < ElementId > elementsToMove , XYZ translation )` |
| Method | RotateElement | — | `public static void RotateElement ( Document document , ElementId elementToRotate , Line axis , double angle )` |
| Method | RotateElements | — | `public static void RotateElements ( Document document , ICollection < ElementId > elementsToRotate , Line axis , double angle )` |