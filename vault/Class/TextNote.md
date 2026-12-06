---
type: TextNote
namespace: Autodesk.Revit.DB
version: 2026
members: 14
tags: [revit-api, class]
---

# TextNote

`Autodesk.Revit.DB.TextNote` · Revit 2026 · 14 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddLeader | — | `public Leader AddLeader ( TextNoteLeaderTypes leaderType )` |
| Method | Create | — | `` |
| Method | Create(Document, ElementId, XYZ, Double, String, ElementId) | — | `public static TextNote Create ( Document document , ElementId viewId , XYZ position , double width , string text , ElementId typeId )` |
| Method | Create(Document, ElementId, XYZ, Double, String, TextNoteOptions) | — | `public static TextNote Create ( Document document , ElementId viewId , XYZ position , double width , string text , TextNoteOptions options )` |
| Method | Create(Document, ElementId, XYZ, String, ElementId) | — | `public static TextNote Create ( Document document , ElementId viewId , XYZ position , string text , ElementId typeId )` |
| Method | Create(Document, ElementId, XYZ, String, TextNoteOptions) | — | `public static TextNote Create ( Document document , ElementId viewId , XYZ position , string text , TextNoteOptions options )` |
| Method | GetFormattedText | — | `public FormattedText GetFormattedText ()` |
| Method | GetLeaders | — | `public IList < Leader > GetLeaders ()` |
| Method | RemoveLeaders | — | `public void RemoveLeaders ()` |
| Method | SetFormattedText | — | `public void SetFormattedText ( FormattedText formattedText )` |
| Property | LeaderCount | — | `public int LeaderCount { get ; }` |
| Property | LeaderLeftAttachment | — | `public LeaderAtachement LeaderLeftAttachment { get ; set ; }` |
| Property | LeaderRightAttachment | — | `public LeaderAtachement LeaderRightAttachment { get ; set ; }` |
| Property | TextNoteType | — | `public TextNoteType TextNoteType { get ; set ; }` |