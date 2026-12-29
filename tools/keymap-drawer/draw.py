#!/usr/bin/env python3
"""Draw every config/*.keymap with keymap-drawer and add a legend for the F-key chords.

Run from the repo root (the draw-keymaps workflow does). Needs `keymap` on PATH.
"""
import pathlib, re, subprocess
from xml.sax.saxutils import escape

OUT = pathlib.Path('tools/keymap-drawer')
CFG = str(OUT / 'config.yaml')

# Chords that only send a key; kanata on the host turns it into the action.
# Labels on the diagrams come from zmk_keycode_map in config.yaml.
LEGEND = [
    ('F13', 'Hub: menu of the other shortcut layers'),
    ('F14', 'OBS layer'),
    ('F15', 'Apps layer: launch or switch apps'),
    ('F16', 'Yabai layer: window management'),
    ('F17', 'Raycast layer'),
    ('F18', 'camelCase mode'),
    ('F19', 'Sys layer: toggles, power, goto, purge, Trash'),
    ('F20', 'Panic: back to the main layer'),
    ('F21', 'kebab-case mode'),
    ('F22', 'SCREAMING-KEBAB mode'),
    ('F23', 'snake_case mode'),
    ('F24', 'SCREAMING_SNAKE mode'),
    ('KP0', 'dot.case mode'),
]

def keymap(*args):
    return subprocess.run(['keymap', '-c', CFG, *args], check=True, capture_output=True, text=True).stdout

def add_legend(svg):
    used = [(k, d) for k, d in LEGEND if re.search(rf'>{k}<', svg)]
    if not used:
        return svg
    head = re.search(r'<svg width="([\d.]+)" height="([\d.]+)" viewBox="0 0 [\d.]+ [\d.]+"', svg)
    width, height = float(head[1]), float(head[2])
    line, x, y = 24, 30, height
    rows = [f'<text x="{x}" y="{y}" style="text-anchor:start;font-weight:bold">Legend (F-key chords need kanata running on the host):</text>']
    half = (len(used) + 1) // 2
    for i, (key, text) in enumerate(used):
        col, row = divmod(i, half)
        cx, cy = x + col * width / 2, y + (row + 1) * line
        rows.append(f'<text x="{cx}" y="{cy}" style="text-anchor:start">{key}  {escape(text)}</text>')
    total = y + (half + 2) * line
    new_head = f'<svg width="{width:g}" height="{total:g}" viewBox="0 0 {width:g} {total:g}"'
    svg = svg[:head.start()] + new_head + svg[head.end():]
    end = svg.rindex('</svg>')
    return svg[:end] + '\n'.join(rows) + '\n' + svg[end:]

for path in sorted(pathlib.Path('config').glob('*.keymap')):
    name = path.stem
    parsed = OUT / f'{name}.yaml'
    parsed.write_text(keymap('parse', '-z', str(path)))
    layout = pathlib.Path('config/hardware_layouts') / f'{name}.dtsi'
    args = ['-d', str(layout)] if layout.exists() else []
    (OUT / f'{name}.svg').write_text(add_legend(keymap('draw', str(parsed), *args)))
    print('drew', name)
