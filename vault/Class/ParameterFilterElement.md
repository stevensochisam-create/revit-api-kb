---
type: ParameterFilterElement
namespace: Autodesk.Revit.DB
version: 2026
members: 16
tags: [revit-api, class]
---

# ParameterFilterElement

`Autodesk.Revit.DB.ParameterFilterElement` · Revit 2026 · 16 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AllRuleParametersApplicable | — | `` |
| Method | AllRuleParametersApplicable(Document, ICollection<ElementId>, ElementFilter) | — | `public static bool AllRuleParametersApplicable ( Document aDocument , ICollection < ElementId > categories , ElementFilter elementFilter )` |
| Method | AllRuleParametersApplicable(ElementFilter) | — | `public bool AllRuleParametersApplicable ( ElementFilter elementFilter )` |
| Method | ClearRules | — | `public void ClearRules ()` |
| Method | Create | — | `` |
| Method | Create(Document, String, ICollection<ElementId>) | — | `public static ParameterFilterElement Create ( Document aDocument , string name , ICollection < ElementId > categories )` |
| Method | Create(Document, String, ICollection<ElementId>, ElementFilter) | — | `public static ParameterFilterElement Create ( Document aDocument , string name , ICollection < ElementId > categories , ElementFilter elementFilter )` |
| Method | ElementFilterIsAcceptableForParameterFilterElement | — | `` |
| Method | ElementFilterIsAcceptableForParameterFilterElement(Document, ISet<ElementId>, ElementFilter) | — | `public static bool ElementFilterIsAcceptableForParameterFilterElement ( Document aDocument , ISet < ElementId > categories , ElementFilter elementFilter )` |
| Method | ElementFilterIsAcceptableForParameterFilterElement(ElementFilter) | — | `public bool ElementFilterIsAcceptableForParameterFilterElement ( ElementFilter elementFilter )` |
| Method | GetCategories | — | `public ICollection < ElementId > GetCategories ()` |
| Method | GetElementFilter | — | `public ElementFilter GetElementFilter ()` |
| Method | GetElementFilterParameters | — | `public ISet < ElementId > GetElementFilterParameters ()` |
| Method | GetElementFilterParametersForCategory | — | `public ISet < ElementId > GetElementFilterParametersForCategory ( ElementId categoryId )` |
| Method | SetCategories | — | `public void SetCategories ( ICollection < ElementId > categories )` |
| Method | SetElementFilter | — | `public bool SetElementFilter ( ElementFilter elementFilter )` |