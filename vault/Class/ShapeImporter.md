---
type: ShapeImporter
namespace: Autodesk.Revit.DB
version: 2026
members: 8
tags: [revit-api, class]
---

# ShapeImporter

`Autodesk.Revit.DB.ShapeImporter` · Revit 2026 · 8 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | ShapeImporter | — | `public ShapeImporter ()` |
| Method | Convert | — | `public IList < GeometryObject > Convert ( Document document , string filename )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | IsServiceAvailable | — | `public static bool IsServiceAvailable ()` |
| Method | SetDefaultLengthUnit | — | `public ShapeImporter SetDefaultLengthUnit ( ImportUnit defaultLengthUnit )` |
| Property | DefaultLengthUnit | — | `public ImportUnit DefaultLengthUnit { get ; }` |
| Property | InputFormat | — | `public ShapeImporterSourceFormat InputFormat { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |