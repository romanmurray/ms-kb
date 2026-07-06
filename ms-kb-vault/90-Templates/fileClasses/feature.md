---
mapWithTag: false
icon: puzzle
tagNames:
filesPaths:
bookmarksGroups:
excludes:
extends:
savedViews: []
favoriteView:
fieldsOrder:
  - f01type
  - f02suite
  - f03category
  - f04aliases
  - f05providedby
  - f06includedin
  - f07relatedfeat
  - f08url
version: "2.32"
limit: 20
fields:
  - name: type
    id: f01type
    type: Select
    options:
      - feature
    path: ""
  - name: suite
    id: f02suite
    type: Select
    options:
      - M365
      - Security
      - Azure
      - D365
      - Copilot
      - Power-Platform
      - Compliance
    path: ""
  - name: category
    id: f03category
    type: Input
    options: []
    path: ""
  - name: aliases
    id: f04aliases
    type: MultiInput
    options: []
    path: ""
  - name: provided-by
    id: f05providedby
    type: MultiFile
    options:
      dvQueryString: "dv.pages()"
    path: ""
  - name: included-in
    id: f06includedin
    type: MultiFile
    options:
      dvQueryString: "dv.pages()"
    path: ""
  - name: related-features
    id: f07relatedfeat
    type: MultiFile
    options:
      dvQueryString: "dv.pages()"
    path: ""
  - name: url
    id: f08url
    type: Input
    options: []
    path: ""
---

_Metadata Menu fileClass for notes with `type: feature`. Fields are defined in the frontmatter above._
