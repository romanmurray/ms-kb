---
type: maintenance
inventory-exempt: true
inventory-exempt-reason: maintenance config (color palette settings)
---
# Color Palette

This note controls the colors used across the vault — graph view nodes and link styling. Edit the YAML block below, save, then run `py _scripts/sync_palette.py` from the project root.

## 1. Edit colors

```yaml
type:
  product:        "#52def4"
  license:        "#ff7f00"
  feature:        "#b37c7a"
  suite:          "#d65c5c"
  architecture:   "#49abb0"
  role:           "#5b9dff"
  industry:       "#ff4444"
  moc:            "#ffffff"

pillars:
  Office-365:     "#0078d4"
  EMS:            "#7b68ee"
  Windows:        "#00adef"
  Power-Platform: "#742774"
  Security:       "#b22222"
  Dynamics-365:   "#112e51"
  Copilot:        "#00b7c3"
  Azure:          "#0072c6"

deployment-model:
  cloud:          "#87ceeb"
  hybrid:         "#ffa500"
  on-prem:        "#8b7355"

in-skus:
  M365-E3:        "#708090"
  M365-E5:        "#2f4f4f"
```

## 2. Current swatches

<!-- SWATCH_TABLE_START -->
| Group | Value | Swatch | Hex |
|---|---|---|---|
| type | product | <span style="background:#52def4;padding:0 2em">　</span> | `#52def4` |
| type | license | <span style="background:#ff7f00;padding:0 2em">　</span> | `#ff7f00` |
| type | feature | <span style="background:#b37c7a;padding:0 2em">　</span> | `#b37c7a` |
| type | suite | <span style="background:#d65c5c;padding:0 2em">　</span> | `#d65c5c` |
| type | architecture | <span style="background:#49abb0;padding:0 2em">　</span> | `#49abb0` |
| type | role | <span style="background:#5b9dff;padding:0 2em">　</span> | `#5b9dff` |
| type | industry | <span style="background:#ff4444;padding:0 2em">　</span> | `#ff4444` |
| type | moc | <span style="background:#ffffff;padding:0 2em">　</span> | `#ffffff` |
| pillars | Office-365 | <span style="background:#0078d4;padding:0 2em">　</span> | `#0078d4` |
| pillars | EMS | <span style="background:#7b68ee;padding:0 2em">　</span> | `#7b68ee` |
| pillars | Windows | <span style="background:#00adef;padding:0 2em">　</span> | `#00adef` |
| pillars | Power-Platform | <span style="background:#742774;padding:0 2em">　</span> | `#742774` |
| pillars | Security | <span style="background:#b22222;padding:0 2em">　</span> | `#b22222` |
| pillars | Dynamics-365 | <span style="background:#112e51;padding:0 2em">　</span> | `#112e51` |
| pillars | Copilot | <span style="background:#00b7c3;padding:0 2em">　</span> | `#00b7c3` |
| pillars | Azure | <span style="background:#0072c6;padding:0 2em">　</span> | `#0072c6` |
| deployment-model | cloud | <span style="background:#87ceeb;padding:0 2em">　</span> | `#87ceeb` |
| deployment-model | hybrid | <span style="background:#ffa500;padding:0 2em">　</span> | `#ffa500` |
| deployment-model | on-prem | <span style="background:#8b7355;padding:0 2em">　</span> | `#8b7355` |
| in-skus | M365-E3 | <span style="background:#708090;padding:0 2em">　</span> | `#708090` |
| in-skus | M365-E5 | <span style="background:#2f4f4f;padding:0 2em">　</span> | `#2f4f4f` |
<!-- SWATCH_TABLE_END -->

## 3. Find new colors

Scan the grid, copy a hex code, paste it into the YAML above.

<!-- COLOR_PICKER_START -->
<!-- Generated. Edit colors in the YAML block above, not here. -->
**Grayscale**

<div style="display:flex;flex-wrap:wrap;gap:1px;margin-bottom:12px;">
<span style="background:#000000;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#000000</span>
<span style="background:#151515;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#151515</span>
<span style="background:#2a2a2a;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#2a2a2a</span>
<span style="background:#3f3f3f;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#3f3f3f</span>
<span style="background:#545454;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#545454</span>
<span style="background:#696969;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#696969</span>
<span style="background:#7e7e7e;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#7e7e7e</span>
<span style="background:#939393;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#939393</span>
<span style="background:#a8a8a8;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#a8a8a8</span>
<span style="background:#bdbdbd;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#bdbdbd</span>
<span style="background:#d2d2d2;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#d2d2d2</span>
<span style="background:#e7e7e7;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#e7e7e7</span>
<span style="background:#fcfcfc;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#fcfcfc</span>
</div>

**Hue × lightness** (saturation 75%)

<div style="display:grid;grid-template-columns:repeat(12,minmax(60px,1fr));gap:1px;">
<span style="background:#420909;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#420909</span>
<span style="background:#422609;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#422609</span>
<span style="background:#424209;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#424209</span>
<span style="background:#264209;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#264209</span>
<span style="background:#094209;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#094209</span>
<span style="background:#094226;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#094226</span>
<span style="background:#094242;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#094242</span>
<span style="background:#092642;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#092642</span>
<span style="background:#090942;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#090942</span>
<span style="background:#260942;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#260942</span>
<span style="background:#420942;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#420942</span>
<span style="background:#420926;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#420926</span>
<span style="background:#6f0f0f;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#6f0f0f</span>
<span style="background:#6f3f0f;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#6f3f0f</span>
<span style="background:#6f6f0f;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#6f6f0f</span>
<span style="background:#3f6f0f;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#3f6f0f</span>
<span style="background:#0f6f0f;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#0f6f0f</span>
<span style="background:#0f6f3f;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#0f6f3f</span>
<span style="background:#0f6f6f;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#0f6f6f</span>
<span style="background:#0f3f6f;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#0f3f6f</span>
<span style="background:#0f0f6f;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#0f0f6f</span>
<span style="background:#3f0f6f;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#3f0f6f</span>
<span style="background:#6f0f6f;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#6f0f6f</span>
<span style="background:#6f0f3f;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#6f0f3f</span>
<span style="background:#9c1616;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#9c1616</span>
<span style="background:#9c5916;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#9c5916</span>
<span style="background:#9c9c16;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#9c9c16</span>
<span style="background:#599c16;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#599c16</span>
<span style="background:#169c16;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#169c16</span>
<span style="background:#169c59;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#169c59</span>
<span style="background:#169c9c;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#169c9c</span>
<span style="background:#16599c;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#16599c</span>
<span style="background:#16169c;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#16169c</span>
<span style="background:#59169c;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#59169c</span>
<span style="background:#9c169c;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#9c169c</span>
<span style="background:#9c1659;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#9c1659</span>
<span style="background:#c81c1c;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#c81c1c</span>
<span style="background:#c8721c;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#c8721c</span>
<span style="background:#c8c81c;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#c8c81c</span>
<span style="background:#72c81c;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#72c81c</span>
<span style="background:#1cc81c;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#1cc81c</span>
<span style="background:#1cc872;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#1cc872</span>
<span style="background:#1cc8c8;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#1cc8c8</span>
<span style="background:#1c72c8;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#1c72c8</span>
<span style="background:#1c1cc8;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#1c1cc8</span>
<span style="background:#721cc8;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#721cc8</span>
<span style="background:#c81cc8;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#c81cc8</span>
<span style="background:#c81c72;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#c81c72</span>
<span style="background:#e23636;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#e23636</span>
<span style="background:#e28c36;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#e28c36</span>
<span style="background:#e2e236;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#e2e236</span>
<span style="background:#8ce236;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#8ce236</span>
<span style="background:#36e236;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#36e236</span>
<span style="background:#36e28c;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#36e28c</span>
<span style="background:#36e2e2;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#36e2e2</span>
<span style="background:#368ce2;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#368ce2</span>
<span style="background:#3636e2;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#3636e2</span>
<span style="background:#8c36e2;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#8c36e2</span>
<span style="background:#e236e2;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#e236e2</span>
<span style="background:#e2368c;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#e2368c</span>
<span style="background:#e86262;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#e86262</span>
<span style="background:#e8a562;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#e8a562</span>
<span style="background:#e8e862;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#e8e862</span>
<span style="background:#a5e862;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#a5e862</span>
<span style="background:#62e862;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#62e862</span>
<span style="background:#62e8a5;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#62e8a5</span>
<span style="background:#62e8e8;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#62e8e8</span>
<span style="background:#62a5e8;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#62a5e8</span>
<span style="background:#6262e8;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#6262e8</span>
<span style="background:#a562e8;color:#fff;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#a562e8</span>
<span style="background:#e862e8;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#e862e8</span>
<span style="background:#e862a5;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#e862a5</span>
<span style="background:#ef8f8f;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#ef8f8f</span>
<span style="background:#efbf8f;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#efbf8f</span>
<span style="background:#efef8f;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#efef8f</span>
<span style="background:#bfef8f;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#bfef8f</span>
<span style="background:#8fef8f;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#8fef8f</span>
<span style="background:#8fefbf;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#8fefbf</span>
<span style="background:#8fefef;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#8fefef</span>
<span style="background:#8fbfef;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#8fbfef</span>
<span style="background:#8f8fef;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#8f8fef</span>
<span style="background:#bf8fef;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#bf8fef</span>
<span style="background:#ef8fef;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#ef8fef</span>
<span style="background:#ef8fbf;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#ef8fbf</span>
<span style="background:#f5bcbc;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#f5bcbc</span>
<span style="background:#f5d8bc;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#f5d8bc</span>
<span style="background:#f5f5bc;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#f5f5bc</span>
<span style="background:#d8f5bc;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#d8f5bc</span>
<span style="background:#bcf5bc;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#bcf5bc</span>
<span style="background:#bcf5d8;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#bcf5d8</span>
<span style="background:#bcf5f5;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#bcf5f5</span>
<span style="background:#bcd8f5;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#bcd8f5</span>
<span style="background:#bcbcf5;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#bcbcf5</span>
<span style="background:#d8bcf5;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#d8bcf5</span>
<span style="background:#f5bcf5;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#f5bcf5</span>
<span style="background:#f5bcd8;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#f5bcd8</span>
<span style="background:#f9dbdb;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#f9dbdb</span>
<span style="background:#f9eadb;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#f9eadb</span>
<span style="background:#f9f9db;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#f9f9db</span>
<span style="background:#eaf9db;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#eaf9db</span>
<span style="background:#dbf9db;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#dbf9db</span>
<span style="background:#dbf9ea;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#dbf9ea</span>
<span style="background:#dbf9f9;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#dbf9f9</span>
<span style="background:#dbeaf9;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#dbeaf9</span>
<span style="background:#dbdbf9;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#dbdbf9</span>
<span style="background:#eadbf9;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#eadbf9</span>
<span style="background:#f9dbf9;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#f9dbf9</span>
<span style="background:#f9dbea;color:#000;padding:6px 2px;text-align:center;font-family:monospace;font-size:0.7em;display:inline-block;width:60px;box-sizing:border-box;">#f9dbea</span>
</div>
<!-- COLOR_PICKER_END -->

---

> [!info]- How this works (one-time setup + details)
>
> **First-time setup:** enable the snippet at **Settings → Appearance → CSS snippets → kb-palette**.
>
> **After running the script:**
> - Link colors (Supercharged Links) — update instantly, no reload.
> - Graph view — press **Ctrl+R** in Obsidian to refresh.
>
> **Files the script writes:**
> - `.obsidian/snippets/kb-palette.css` — link colors (the `type` group only).
> - `.obsidian/graph.json` — graph view (every group). Other graph settings (zoom, physics) are left alone.
>
> **Add a color:** add a `key: "#hex"` line under the right group.
> **Remove a color:** delete the line.
>
> **Which groups feed which surface:** only `type` affects link colors. All groups affect graph view.
