---
type: index
---


## Subfolders
```dataview
TABLE WITHOUT ID file.link AS "Folder", description AS "About"
WHERE type = "index" AND file.folder != this.file.folder
AND length(split(file.folder, "/")) = 1
AND (lower(file.folder) = lower(file.name) OR endswith(lower(file.folder), "/" + lower(file.name)))
SORT file.name ASC
```

## Notes
```dataview
TABLE WITHOUT ID file.link AS "Note", description AS "About", dateformat(file.cday, "yyyy-MM-dd") AS "Last Updated"
WHERE file.folder = this.file.folder
AND file.name != this.file.name
AND type != "index"
SORT file.cday DESC
```
