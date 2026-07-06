---
mapWithTag: false
icon: ticket
tagNames:
filesPaths:
bookmarksGroups:
excludes:
extends:
savedViews: []
favoriteView:
fieldsOrder:
  - l01type
  - l02suite
  - l_skufam
  - l03category
  - l04aliases
  - l05price
  - l_billing
  - l06prereqs
  - l07incprod
  - l08incfeat
  - l_bestfor
  - l09compatadd
  - l10stepup
  - l11stepdown
  - l12url
version: "2.32"
limit: 20
fields:
  - name: type
    id: l01type
    type: Select
    options:
      - license
    path: ""
  - name: suite
    id: l02suite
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
  - name: sku-family
    id: l_skufam
    type: Input
    options: []
    path: ""
  - name: category
    id: l03category
    type: Input
    options: []
    path: ""
  - name: aliases
    id: l04aliases
    type: MultiInput
    options: []
    path: ""
  - name: price-usd
    id: l05price
    type: Input
    options: []
    path: ""
  - name: billing
    id: l_billing
    type: Input
    options: []
    path: ""
  - name: prerequisites
    id: l06prereqs
    type: MultiFile
    options:
      dvQueryString: "dv.pages()"
    path: ""
  - name: includes-products
    id: l07incprod
    type: MultiFile
    options:
      dvQueryString: "dv.pages()"
    path: ""
  - name: includes-features
    id: l08incfeat
    type: MultiFile
    options:
      dvQueryString: "dv.pages()"
    path: ""
  - name: best-for-roles
    id: l_bestfor
    type: MultiFile
    options:
      dvQueryString: "dv.pages()"
    path: ""
  - name: compatible-addons
    id: l09compatadd
    type: MultiFile
    options:
      dvQueryString: "dv.pages()"
    path: ""
  - name: step-up
    id: l10stepup
    type: MultiFile
    options:
      dvQueryString: "dv.pages()"
    path: ""
  - name: step-down
    id: l11stepdown
    type: MultiFile
    options:
      dvQueryString: "dv.pages()"
    path: ""
  - name: url
    id: l12url
    type: Input
    options: []
    path: ""
---

_Metadata Menu fileClass for notes with `type: license`. Fields are defined in the frontmatter above._
