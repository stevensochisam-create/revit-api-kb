---
type: ContourSetting
namespace: Autodesk.Revit.DB
version: 2026
members: 10
tags: [revit-api, class]
---

# ContourSetting

`Autodesk.Revit.DB.ContourSetting` · Revit 2026 · 10 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddContourRange | — | `public ContourSettingItem AddContourRange ( double start , double stop , double step , ElementId subcategoryId )` |
| Method | AddSingleContour | — | `public ContourSettingItem AddSingleContour ( double elevation , ElementId subcategoryId )` |
| Method | DisableItem | — | `public void DisableItem ( ContourSettingItem item )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | EnableItem | — | `public void EnableItem ( ContourSettingItem item )` |
| Method | GetContourSettingItems | — | `public IList < ContourSettingItem > GetContourSettingItems ()` |
| Method | GetItemIndex | — | `public int GetItemIndex ( ContourSettingItem item )` |
| Method | IsItemEnabled | — | `public bool IsItemEnabled ( ContourSettingItem item )` |
| Method | RemoveItem | — | `public void RemoveItem ( ContourSettingItem item )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |