---
mapWithTag: false
icon: package
tagNames:
filesPaths:
bookmarksGroups:
excludes:
extends:
savedViews: []
favoriteView:
fieldsOrder:
  - p01type
  - p02suite
  - p_pillars
  - p03category
  - p04aliases
  - p05vendor
  - p06status
  - p_deplmod
  - p_inskus
  - p07prereqs
  - p08partof
  - p09includedin
  - p10provides
  - p11related
  - p12url
version: "2.32"
limit: 20
fields:
  - name: type
    id: p01type
    type: Select
    options:
      - product
    path: ""
  - name: suite
    id: p02suite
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
  - name: pillars
    id: p_pillars
    type: MultiInput
    options: []
    path: ""
  - name: category
    id: p03category
    type: Input
    options: []
    path: ""
  - name: aliases
    id: p04aliases
    type: MultiInput
    options: []
    path: ""
  - name: vendor
    id: p05vendor
    type: Input
    options: []
    path: ""
  - name: status
    id: p06status
    type: Select
    options:
      - GA
      - Preview
      - Deprecated
      - Retired
    path: ""
  - name: deployment-model
    id: p_deplmod
    type: MultiInput
    options: []
    path: ""
  - name: in-skus
    id: p_inskus
    type: MultiInput
    options: []
    path: ""
  - name: prerequisites
    id: p07prereqs
    type: MultiFile
    options:
      dvQueryString: "dv.pages()"
    path: ""
  - name: part-of
    id: p08partof
    type: MultiFile
    options:
      dvQueryString: "dv.pages()"
    path: ""
  - name: included-in
    id: p09includedin
    type: MultiFile
    options:
      dvQueryString: "dv.pages()"
    path: ""
  - name: provides
    id: p10provides
    type: MultiFile
    options:
      dvQueryString: "dv.pages()"
    path: ""
  - name: related
    id: p11related
    type: MultiFile
    options:
      dvQueryString: "dv.pages()"
    path: ""
  - name: url
    id: p12url
    type: Input
    options: []
    path: ""
---

_Metadata Menu fileClass for notes with `type: product`. Fields are defined in the frontmatter above._
