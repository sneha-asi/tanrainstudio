# Plan types

The shot-size taxonomy for the Plan column. The code is used in the `data-plan` attribute and the filter; the full label is what the badge shows.

| Code | Label | Badge class | Use for |
|---|---|---|---|
| `WS` | Wide shot | `p-ws` | Establishing, full body, location-heavy |
| `MS` | Medium shot | `p-ms` | Waist up, dialogue, two-shots |
| `CU` | Close-up | `p-cu` | Head and shoulders, reactions |
| `ECU` | Extreme close-up | `p-ecu` | Eyes, hands, props, screens |
| `MACRO` | Macro | `p-macro` | Pores, droplets, fabric texture |
| `PAN` | Pan | `p-pan` | Slow horizontal or vertical pans |
| `OS` | Off-screen sound | `p-os` | Audio cue, no visual change |
| `VO` | Voice-over | `p-vo` | Voice over the previous visual |
| `VO+MS` | VO · medium shot | `p-vo` | Voice-over during a medium shot |
| `DISSOLVE` | Dissolve | `p-dis` | Transition between scenes |

## In the HTML

```html
<tr data-scene="21" data-plan="ECU" data-beat="21-4">
  <td class="c-num">21.4<span class="dur">3.2s</span></td>
  <td class="c-plan"><span class="badge p-ecu">Extreme close-up</span></td>
  ...
</tr>
```

The filter dropdown uses the code as the option value and the label as the visible text: `<option value="ECU">Extreme close-up</option>`.

## Don't invent new codes

If a shot doesn't fit, pick the closest code. The taxonomy is deliberately coarse; fine distinctions go in the Camera column.

## Camera column

Free-form English. Common entries: `Static`, `Handheld`, `Wide / static`, `Push-in`, `Pull-out`, `Dolly L→R`, `Dolly R→L`, `Slow pan`, `Crane up`, `Crane down`, `Top-shot freeze`, `One-er, 50mm`, `Handheld, from inside`, and `—` for transitions such as dissolves.

## Older HTML files

Older shotlists used Cyrillic badge classes. If reusing their CSS, rename the classes (colours stay the same): `p-op` → `p-ws`, `p-sp` → `p-ms`, `p-kp` → `p-cu`, `p-dkp` → `p-ecu`, `p-vyk` → `p-os`, and update the filter JS to the English codes.
