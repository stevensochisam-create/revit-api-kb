---
type: ViewSystemsAnalysisReport
namespace: Autodesk.Revit.DB.Analysis
version: 2026
members: 11
tags: [revit-api, class]
---

# ViewSystemsAnalysisReport

`Autodesk.Revit.DB.Analysis.ViewSystemsAnalysisReport` · Revit 2026 · 11 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CancelSystemsAnalysis | — | `public static void CancelSystemsAnalysis ( Document document , ElementId reportElement )` |
| Method | Create | — | `public static ViewSystemsAnalysisReport Create ( Document document , string viewName )` |
| Method | GetLatestSystemsAnalysisReport | — | `public static ElementId GetLatestSystemsAnalysisReport ( Document document )` |
| Method | GetReportContent | — | `public string GetReportContent ()` |
| Method | IsAnalysisCompleted | — | `public bool IsAnalysisCompleted ()` |
| Method | RequestSystemsAnalysis | — | `public void RequestSystemsAnalysis ( SystemsAnalysisOptions options )` |
| Property | AnalysisDateAndTime | — | `public DateTime AnalysisDateAndTime { get ; }` |
| Property | ReportStyle | — | `public SystemsAnalysisReportStyle ReportStyle { get ; set ; }` |
| Property | SystemsAnalysisOutputFolder | — | `public string SystemsAnalysisOutputFolder { get ; }` |
| Property | SystemsAnalysisWorkflowFile | — | `public string SystemsAnalysisWorkflowFile { get ; }` |
| Property | WeatherFile | — | `public string WeatherFile { get ; }` |