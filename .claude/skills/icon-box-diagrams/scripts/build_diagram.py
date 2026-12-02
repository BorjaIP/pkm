#!/usr/bin/env python3
import argparse
import json
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

DEFAULTS = {
    "margin": 40,
    "column_gap": 260,
    "column_width": 340,
    "node_gap": 36,
    "pad": 18,
    "icon_size": 48,
    "subicon_size": 24,
    "label_size": 25,
    "sublabel_size": 22,
    "edge_label_size": 22,
    "column_title_size": 24,
    "badge_size": 20,
    "legend_size": 21,
    "char_width": 0.52,
    "bold_char_width": 0.57,
    "line_height": 1.3,
    "title_gap": 56,
    "valign": "middle",
    "font_family": "-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif",
}

EDGE_STYLES = {
    "solid": "",
    "dashed": "10 7",
    "dotted": "3 6",
}


def wrap(text, max_px, size, char_width):
    limit = max(4, int(max_px / (size * char_width)))
    words = text.split()
    lines, current = [], ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if len(candidate) <= limit or not current:
            current = candidate
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines or [""]


def text_px(text, size, char_width):
    return len(text) * size * char_width


def wrap_path(data, width=110):
    out, line = [], ""
    for token in re.split(r"(?=[MmLlHhVvCcSsQqTtAaZz])", data):
        if line and len(line) + len(token) > width:
            out.append(line)
            line = token
        else:
            line += token
    out.append(line)
    return "\n".join(part for part in out if part)


class IconLibrary:
    def __init__(self, directory, prefix, colours):
        self.directory = Path(directory)
        self.prefix = prefix
        self.colours = colours
        self.symbols = {}
        self.ratios = {}

    def symbol_id(self, name):
        return f"{self.prefix}ic-{re.sub(r'[^a-zA-Z0-9_-]', '-', name)}"

    def ratio(self, name):
        self.load(name)
        return self.ratios[name]

    def load(self, name):
        if name in self.symbols:
            return self.symbol_id(name)
        path = self.directory / f"{name}.svg"
        raw = path.read_text(encoding="utf-8")
        raw = re.sub(r"<\?xml[^>]*\?>", "", raw)
        raw = re.sub(r"<!DOCTYPE[^>]*>", "", raw)
        raw = re.sub(r"<!--.*?-->", "", raw, flags=re.S)
        root = re.search(r"<svg\b([^>]*)>(.*)</svg>", raw, flags=re.S)
        if not root:
            raise ValueError(f"no <svg> root in {path}")
        attrs, inner = root.group(1), root.group(2)
        inner = re.sub(r"<title>.*?</title>", "", inner, flags=re.S)
        viewbox = re.search(r'viewBox="([^"]+)"', attrs)
        if viewbox:
            vb = viewbox.group(1)
        else:
            width = re.search(r'width="([\d.]+)', attrs)
            height = re.search(r'height="([\d.]+)', attrs)
            vb = f"0 0 {width.group(1) if width else 24} {height.group(1) if height else 24}"
        parts = [float(p) for p in vb.replace(",", " ").split()]
        self.ratios[name] = parts[2] / parts[3] if parts[3] else 1.0
        local = f"{self.symbol_id(name)}-"
        ids = re.findall(r'\bid="([^"]+)"', inner)
        for old in sorted(set(ids), key=len, reverse=True):
            new = local + re.sub(r"[^a-zA-Z0-9_-]", "-", old)
            inner = re.sub(rf'\bid="{re.escape(old)}"', f'id="{new}"', inner)
            inner = re.sub(rf"url\(#{re.escape(old)}\)", f"url(#{new})", inner)
            inner = re.sub(rf'(xlink:href|href)="#{re.escape(old)}"', rf'\1="#{new}"', inner)
        inner = re.sub(r'\bd="([^"]*)"', lambda m: f'd="{wrap_path(m.group(1))}"', inner)
        inner = re.sub(r">\s*<", ">\n<", inner)
        root_fill = re.search(r'\bfill="([^"]+)"', attrs)
        has_fill = "fill=" in inner or "fill:" in inner
        if not has_fill and not (root_fill and root_fill.group(1) != "none"):
            colour = self.colours.get(name, "#212529")
            inner = f'<g fill="{colour}">{inner}</g>'
        elif root_fill and root_fill.group(1) != "none" and not has_fill:
            inner = f'<g fill="{root_fill.group(1)}">{inner}</g>'
        self.symbols[name] = f'<symbol id="{self.symbol_id(name)}" viewBox="{vb}">{inner.strip()}</symbol>'
        return self.symbol_id(name)

    def use(self, name, x, y, height, width=None):
        sid = self.load(name)
        w = width if width is not None else height * self.ratios[name]
        return f'<use href="#{sid}" x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{height:.1f}"/>', w

    def defs(self):
        return "".join(self.symbols.values())


class Diagram:
    def __init__(self, spec, icons_dir):
        self.spec = spec
        self.cfg = {**DEFAULTS, **spec.get("layout", {})}
        self.prefix = spec.get("id_prefix", "d-")
        self.icons = IconLibrary(icons_dir, self.prefix, spec.get("icon_colours", {}))
        self.columns = spec["columns"]
        self.nodes = {n["id"]: dict(n) for n in spec["nodes"]}
        self.markers = {}
        self.out = []

    def col_index(self, col_id):
        for i, col in enumerate(self.columns):
            if col["id"] == col_id:
                return i
        raise KeyError(col_id)

    def measure(self):
        c = self.cfg
        for node in self.nodes.values():
            col = self.columns[self.col_index(node["column"])]
            width = node.get("width", col.get("width", c["column_width"]))
            node["w"] = width
            layout = node.get("icon_layout", "left")
            icon_h = node.get("icon_size", c["icon_size"])
            icon_names = node.get("icons") or ([node["icon"]] if node.get("icon") else [])
            node["icon_names"] = icon_names
            if layout == "top" or not icon_names:
                text_w = width - 2 * c["pad"]
                text_x_off = c["pad"]
            else:
                icons_w = sum(icon_h * self.icons.ratio(n) for n in icon_names) + 8 * (len(icon_names) - 1)
                text_x_off = c["pad"] + icons_w + 14
                text_w = width - text_x_off - c["pad"]
            node["text_x_off"] = text_x_off
            label_size = node.get("label_size", c["label_size"])
            node["label_lines"] = wrap(node.get("label", ""), text_w, label_size, c["bold_char_width"])
            sub_lines = []
            for sub in node.get("sublabels", []):
                entry = sub if isinstance(sub, dict) else {"text": sub}
                sub_w = text_w - (c["subicon_size"] + 8 if entry.get("icon") else 0)
                for i, line in enumerate(wrap(entry["text"], sub_w, c["sublabel_size"], c["char_width"])):
                    sub_lines.append({"text": line, "icon": entry.get("icon") if i == 0 else None,
                                      "indent": bool(entry.get("icon")), "colour": entry.get("colour")})
            node["sub_lines"] = sub_lines
            lh_label = label_size * c["line_height"]
            lh_sub = c["sublabel_size"] * c["line_height"]
            text_h = len(node["label_lines"]) * lh_label + len(sub_lines) * lh_sub
            if layout == "top" and icon_names:
                content_h = icon_h + 12 + text_h
            else:
                content_h = max(text_h, icon_h if icon_names else 0)
            node["h"] = max(node.get("min_h", 0), content_h + 2 * c["pad"])
            node["badge_h"] = (c["badge_size"] * 1.9 + 14) if node.get("badges") else 0

    def place(self):
        c = self.cfg
        x = c["margin"]
        col_heights = []
        for i, col in enumerate(self.columns):
            col["x"] = x
            col["w"] = col.get("width", c["column_width"])
            members = [n for n in self.nodes.values() if n["column"] == col["id"]]
            members.sort(key=lambda n: n.get("order", 0))
            col["members"] = members
            col["node_gap"] = col.get("node_gap", c["node_gap"])
            height = sum(n["h"] + n["badge_h"] for n in members) + col["node_gap"] * max(0, len(members) - 1)
            col_heights.append(height)
            gap = col.get("gap_after", c["column_gap"])
            x += col["w"] + (gap if i < len(self.columns) - 1 else 0)
        self.width = x + c["margin"]
        has_titles = any(col.get("title") for col in self.columns)
        top = c["margin"] + (c["title_gap"] if has_titles else 0)
        self.body_top = top
        tallest = max(col_heights) if col_heights else 0
        for col, height in zip(self.columns, col_heights):
            y = top if c["valign"] == "top" else top + (tallest - height) / 2
            for node in col["members"]:
                y += node["badge_h"]
                node["x"] = col["x"] + (col["w"] - node["w"]) / 2
                node["y"] = y
                y += node["h"] + col["node_gap"]
        self.body_bottom = top + tallest

    def marker(self, colour):
        key = colour.lstrip("#")
        if key not in self.markers:
            mid = f"{self.prefix}arrow-{key}"
            self.markers[key] = (
                f'<marker id="{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" '
                f'markerWidth="15" markerHeight="15" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{colour}"/></marker>'
            )
        return f"{self.prefix}arrow-{key}"

    def draw_text_block(self, lines, x, y, size, anchor="start", weight="400", colour="#212529", italic=False):
        c = self.cfg
        lh = size * c["line_height"]
        parts = []
        for i, line in enumerate(lines):
            style = ' font-style="italic"' if italic else ""
            parts.append(
                f'<text x="{x:.1f}" y="{y + size + i * lh:.1f}" font-size="{size}" font-weight="{weight}" '
                f'fill="{colour}" text-anchor="{anchor}"{style}>{escape(line)}</text>'
            )
        return "".join(parts), len(lines) * lh

    def draw_node(self, node):
        c = self.cfg
        fill = node.get("fill", "#ffffff")
        stroke = node.get("colour", "#495057")
        dash = ' stroke-dasharray="9 6"' if node.get("dashed") else ""
        self.out.append(
            f'<rect x="{node["x"]:.1f}" y="{node["y"]:.1f}" width="{node["w"]:.1f}" height="{node["h"]:.1f}" '
            f'rx="16" fill="{fill}" stroke="{stroke}" stroke-width="2.5"{dash}/>'
        )
        icon_h = node.get("icon_size", c["icon_size"])
        label_size = node.get("label_size", c["label_size"])
        layout = node.get("icon_layout", "left")
        if layout == "top" and node["icon_names"]:
            total_w = sum(icon_h * self.icons.ratio(n) for n in node["icon_names"]) + 8 * (len(node["icon_names"]) - 1)
            ix = node["x"] + (node["w"] - total_w) / 2
            for name in node["icon_names"]:
                svg, w = self.icons.use(name, ix, node["y"] + c["pad"], icon_h)
                self.out.append(svg)
                ix += w + 8
            ty = node["y"] + c["pad"] + icon_h + 12
            cx = node["x"] + node["w"] / 2
            block, used = self.draw_text_block(node["label_lines"], cx, ty, label_size, "middle", "700")
            self.out.append(block)
            self.draw_sublines(node, cx, ty + used, "middle")
            return
        text_h = len(node["label_lines"]) * label_size * c["line_height"] + len(node["sub_lines"]) * c["sublabel_size"] * c["line_height"]
        content_h = max(text_h, icon_h if node["icon_names"] else 0)
        top = node["y"] + (node["h"] - content_h) / 2
        ix = node["x"] + c["pad"]
        for name in node["icon_names"]:
            svg, w = self.icons.use(name, ix, top + (content_h - icon_h) / 2 if text_h < icon_h else top, icon_h)
            self.out.append(svg)
            ix += w + 8
        tx = node["x"] + node["text_x_off"]
        ty = top + (content_h - text_h) / 2
        block, used = self.draw_text_block(node["label_lines"], tx, ty, label_size, "start", "700")
        self.out.append(block)
        self.draw_sublines(node, tx, ty + used, "start")

    def draw_sublines(self, node, x, y, anchor):
        c = self.cfg
        size = c["sublabel_size"]
        lh = size * c["line_height"]
        for i, line in enumerate(node["sub_lines"]):
            ly = y + i * lh
            colour = line.get("colour") or "#343a40"
            if anchor == "middle":
                tw = text_px(line["text"], size, c["char_width"]) + (c["subicon_size"] + 8 if line["icon"] else 0)
                lx = x - tw / 2
            else:
                lx = x
            if line["icon"]:
                svg, w = self.icons.use(line["icon"], lx, ly + (lh - c["subicon_size"]) / 2 + 1, c["subicon_size"])
                self.out.append(svg)
                lx += c["subicon_size"] + 8
            elif line["indent"]:
                lx += c["subicon_size"] + 8
            self.out.append(
                f'<text x="{lx:.1f}" y="{ly + size:.1f}" font-size="{size}" fill="{colour}">{escape(line["text"])}</text>'
            )

    def draw_badges(self, node):
        c = self.cfg
        badges = node.get("badges", [])
        size = c["badge_size"]
        h = size * 1.9
        widths = []
        for b in badges:
            w = text_px(b["text"], size, c["bold_char_width"]) + 28 + ((size + 6) if b.get("icon") else 0)
            widths.append(w)
        total = sum(widths) + 12 * (len(widths) - 1)
        x = node["x"] + (node["w"] - total) / 2
        y = node["y"] - h - 12
        for b, w in zip(badges, widths):
            self.out.append(
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h / 2:.1f}" '
                f'fill="{b.get("fill", "#fff3bf")}" stroke="{b.get("colour", "#e67700")}" stroke-width="2"/>'
            )
            tx = x + 14
            if b.get("icon"):
                svg, _ = self.icons.use(b["icon"], tx, y + (h - size) / 2, size)
                self.out.append(svg)
                tx += size + 6
            self.out.append(
                f'<text x="{tx:.1f}" y="{y + h / 2 + size * 0.36:.1f}" font-size="{size}" font-weight="700" '
                f'fill="{b.get("text_colour", "#212529")}">{escape(b["text"])}</text>'
            )
            x += w + 12

    def route_edges(self):
        c = self.cfg
        edges = [dict(e) for e in self.spec.get("edges", [])]
        ports_in, ports_out = {}, {}
        for e in edges:
            s, t = self.nodes[e["from"]], self.nodes[e["to"]]
            si, ti = self.col_index(s["column"]), self.col_index(t["column"])
            if si == ti:
                e["kind"] = "vertical"
                between = [n for n in self.columns[si]["members"]
                           if min(s["y"], t["y"]) < n["y"] < max(s["y"], t["y"]) and n is not s and n is not t]
                e["kind"] = "bracket" if between else "vertical"
            else:
                e["kind"] = "horizontal"
                e["dir"] = 1 if ti > si else -1
                ports_out.setdefault((s["id"], e["dir"]), []).append(e)
                ports_in.setdefault((t["id"], -e["dir"]), []).append(e)
        for (nid, _), group in ports_out.items():
            n = self.nodes[nid]
            group.sort(key=lambda e: self.nodes[e["to"]]["y"])
            for i, e in enumerate(group):
                e["sy"] = n["y"] + n["h"] * (i + 1) / (len(group) + 1)
        for (nid, _), group in ports_in.items():
            n = self.nodes[nid]
            group.sort(key=lambda e: e["sy"])
            span_top, span = n["y"] + n["h"] * 0.2, n["h"] * 0.6
            for i, e in enumerate(group):
                e["ty"] = span_top + span * ((i + 1) / (len(group) + 1)) if len(group) > 1 else n["y"] + n["h"] / 2
        gaps = {}
        for e in edges:
            if e["kind"] != "horizontal":
                continue
            s, t = self.nodes[e["from"]], self.nodes[e["to"]]
            if abs(e["sy"] - e["ty"]) < 1:
                e["ty"] = e["sy"]
            key = (min(self.col_index(s["column"]), self.col_index(t["column"])))
            gaps.setdefault(key, []).append(e)
        for key, group in gaps.items():
            col = self.columns[key]
            gap_start = col["x"] + col["w"]
            gap = col.get("gap_after", c["column_gap"])
            bend = [e for e in group if abs(e["sy"] - e["ty"]) >= 1]
            down = sorted([e for e in bend if e["ty"] > e["sy"]], key=lambda e: e["sy"])
            up = sorted([e for e in bend if e["ty"] < e["sy"]], key=lambda e: -e["sy"])
            step = col.get("elbow_step", 14)
            label_room = gap * col.get("label_fraction", 0.62)
            for seq in (down, up):
                for rank, e in enumerate(seq):
                    offset = label_room + (len(seq) - 1 - rank) * step
                    e["elbow"] = gap_start + min(offset, gap - 30) if e["dir"] == 1 else gap_start + gap - min(offset, gap - 30)
            for e in group:
                e["gap_start"], e["gap_end"] = gap_start, gap_start + gap
                e["label_room"] = label_room - 14
        bracket_slots = {}
        for e in edges:
            if e["kind"] == "bracket":
                col = self.nodes[e["from"]]["column"]
                bracket_slots.setdefault(col, []).append(e)
                e["slot"] = len(bracket_slots[col])
        return edges

    def draw_edge(self, e):
        c = self.cfg
        s, t = self.nodes[e["from"]], self.nodes[e["to"]]
        colour = e.get("colour", "#495057")
        width = e.get("width", 2.5)
        dash = EDGE_STYLES.get(e.get("style", "solid"), "")
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        marker = self.marker(colour)
        ends = e.get("arrows", "end")
        marker_attr = ""
        if ends in ("end", "both"):
            marker_attr += f' marker-end="url(#{marker})"'
        if ends in ("start", "both"):
            marker_attr += f' marker-start="url(#{marker})"'
        size = c["edge_label_size"]
        label = e.get("label", "")
        if e["kind"] == "horizontal":
            sx = s["x"] + s["w"] if e["dir"] == 1 else s["x"]
            tx = t["x"] - 4 if e["dir"] == 1 else t["x"] + t["w"] + 4
            if e["sy"] == e["ty"]:
                d = f"M{sx:.1f},{e['sy']:.1f} H{tx:.1f}"
                room = abs(tx - sx) - 24
                lx = (sx + tx) / 2
                anchor = "middle"
            else:
                d = f"M{sx:.1f},{e['sy']:.1f} H{e['elbow']:.1f} V{e['ty']:.1f} H{tx:.1f}"
                room = e["label_room"]
                lx = sx + 12 if e["dir"] == 1 else sx - 12
                anchor = "start" if e["dir"] == 1 else "end"
            self.out.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}"{dash_attr}{marker_attr}/>')
            if label:
                lines = wrap(label, room, size, c["char_width"])
                lh = size * c["line_height"]
                top = e["sy"] - 8 - len(lines) * lh
                self.label_box(lines, lx, top, size, anchor, e.get("label_colour", colour))
        elif e["kind"] == "vertical":
            cx = s["x"] + s["w"] / 2 + e.get("x_offset", 0)
            if t["y"] > s["y"]:
                sy, ty = s["y"] + s["h"], t["y"] - 4
            else:
                sy, ty = s["y"], t["y"] + t["h"] + 4
            if t.get("badges") and t["y"] > s["y"]:
                ty = t["y"] - t["badge_h"] - 4
            self.out.append(
                f'<path d="M{cx:.1f},{sy:.1f} V{ty:.1f}" fill="none" stroke="{colour}" stroke-width="{width}"{dash_attr}{marker_attr}/>'
            )
            if label:
                lines = wrap(label, s["w"] / 2 - 24, size, c["char_width"])
                lh = size * c["line_height"]
                mid = (sy + ty) / 2 - len(lines) * lh / 2
                self.label_box(lines, cx + 14, mid, size, "start", e.get("label_colour", colour))
        else:
            sy = s["y"] + s["h"] * e.get("from_at", 0.75)
            ty = t["y"] + t["h"] * e.get("to_at", 0.25)
            if e.get("side", "right") == "left":
                side_x = min(s["x"], t["x"]) - 22 - 16 * (e["slot"] - 1)
                d = f"M{s['x']:.1f},{sy:.1f} H{side_x:.1f} V{ty:.1f} H{t['x'] - 4:.1f}"
                label_x, anchor = side_x - 10, "end"
            else:
                side_x = max(s["x"] + s["w"], t["x"] + t["w"]) + 22 + 16 * (e["slot"] - 1)
                d = f"M{s['x'] + s['w']:.1f},{sy:.1f} H{side_x:.1f} V{ty:.1f} H{t['x'] + t['w'] + 4:.1f}"
                label_x, anchor = side_x + 10, "start"
            self.out.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}"{dash_attr}{marker_attr}/>')
            if label:
                lines = wrap(label, 200, size, c["char_width"])
                self.label_box(lines, label_x, (sy + ty) / 2 - size, size, anchor, e.get("label_colour", colour))

    def label_box(self, lines, x, top, size, anchor, colour):
        c = self.cfg
        lh = size * c["line_height"]
        w = max(text_px(l, size, c["char_width"]) for l in lines) + 10
        bx = x - 5 if anchor == "start" else (x - w + 5 if anchor == "end" else x - w / 2)
        self.out.append(
            f'<rect x="{bx:.1f}" y="{top - 2:.1f}" width="{w:.1f}" height="{len(lines) * lh + 4:.1f}" fill="#ffffff" fill-opacity="0.92" rx="4"/>'
        )
        block, _ = self.draw_text_block(lines, x, top - size * 0.12, size, anchor, "600", colour)
        self.out.append(block)

    def draw_column_titles(self):
        c = self.cfg
        for col in self.columns:
            if col.get("title"):
                self.out.append(
                    f'<text x="{col["x"] + col["w"] / 2:.1f}" y="{c["margin"] + c["column_title_size"]:.1f}" '
                    f'font-size="{c["column_title_size"]}" font-weight="700" fill="#495057" text-anchor="middle" '
                    f'letter-spacing="0.5">{escape(col["title"])}</text>'
                )

    def draw_legend(self, y):
        c = self.cfg
        size = c["legend_size"]
        x = c["margin"]
        for item in self.spec.get("legend", []):
            if item.get("type") == "badge":
                w = text_px(item["text"], size, c["bold_char_width"]) + 24
                self.out.append(
                    f'<rect x="{x:.1f}" y="{y - size:.1f}" width="{w:.1f}" height="{size * 1.5:.1f}" rx="{size * 0.75:.1f}" '
                    f'fill="{item.get("fill", "#fff3bf")}" stroke="{item.get("colour", "#e67700")}" stroke-width="2"/>'
                )
                self.out.append(
                    f'<text x="{x + 12:.1f}" y="{y + size * 0.15:.1f}" font-size="{size}" font-weight="700" fill="#212529">{escape(item["text"])}</text>'
                )
                x += w + 32
                continue
            colour = item.get("colour", "#495057")
            dash = EDGE_STYLES.get(item.get("style", "solid"), "")
            dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
            self.out.append(
                f'<path d="M{x:.1f},{y - size * 0.35:.1f} H{x + 48:.1f}" stroke="{colour}" stroke-width="{item.get("width", 3)}"{dash_attr} '
                f'marker-end="url(#{self.marker(colour)})"/>'
            )
            self.out.append(f'<text x="{x + 60:.1f}" y="{y:.1f}" font-size="{size}" fill="#343a40">{escape(item["text"])}</text>')
            x += 60 + text_px(item["text"], size, c["char_width"]) + 36
        return x

    def render(self):
        self.measure()
        self.place()
        edges = self.route_edges()
        self.draw_column_titles()
        for e in edges:
            if e.get("layer", "under") == "under":
                self.draw_edge(e)
        for node in self.nodes.values():
            self.draw_node(node)
            if node.get("badges"):
                self.draw_badges(node)
        for e in edges:
            if e.get("layer") == "over":
                self.draw_edge(e)
        bracket_extra = max([0] + [48 for e in edges if e["kind"] == "bracket"])
        y = self.body_bottom + 30
        if self.spec.get("legend"):
            y += self.cfg["legend_size"] + 12
            legend_end = self.draw_legend(y)
            self.width = max(self.width, legend_end + self.cfg["margin"])
        for note in self.spec.get("footnotes", []):
            y += self.cfg["legend_size"] * 1.4
            self.out.append(f'<text x="{self.cfg["margin"]}" y="{y:.1f}" font-size="{self.cfg["legend_size"] - 3}" fill="#868e96">{escape(note)}</text>')
        height = y + self.cfg["margin"]
        width = self.width + bracket_extra
        title = escape(self.spec.get("title", "diagram"))
        desc = escape(self.spec.get("description", ""))
        defs = "\n".join(self.icons.symbols.values()) + "\n" + "\n".join(self.markers.values())
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width:.0f} {height:.0f}" '
            f'width="{width:.0f}" height="{height:.0f}" role="img" aria-labelledby="{self.prefix}title {self.prefix}desc" '
            f'font-family="{self.cfg["font_family"]}">'
            f'<title id="{self.prefix}title">{title}</title><desc id="{self.prefix}desc">{desc}</desc>'
            f'\n<defs>\n{defs}\n</defs>\n<rect width="100%" height="100%" fill="#ffffff"/>\n'
            + "\n".join(self.out)
            + "\n</svg>"
        )


def check_overlaps(diagram):
    problems = []
    nodes = list(diagram.nodes.values())
    for i, a in enumerate(nodes):
        for b in nodes[i + 1:]:
            if a["x"] < b["x"] + b["w"] and b["x"] < a["x"] + a["w"] and a["y"] - a["badge_h"] < b["y"] + b["h"] and b["y"] - b["badge_h"] < a["y"] + a["h"]:
                problems.append(f"overlap: {a['id']} / {b['id']}")
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(description="Build a self-contained SVG box diagram from a JSON spec.")
    parser.add_argument("spec", help="JSON spec file; a list of specs builds several diagrams")
    parser.add_argument("--icons", required=True, help="directory with <name>.svg icon files")
    parser.add_argument("--out", required=True, help="output SVG path; for a list spec, a directory")
    args = parser.parse_args(argv)
    spec = json.loads(Path(args.spec).read_text(encoding="utf-8"))
    specs = spec if isinstance(spec, list) else [spec]
    out = Path(args.out)
    for item in specs:
        diagram = Diagram(item, args.icons)
        svg = diagram.render()
        target = out / f"{item['name']}.svg" if isinstance(spec, list) else out
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(svg, encoding="utf-8")
        problems = check_overlaps(diagram)
        print(f"{target}: {len(svg)} bytes, {len(diagram.nodes)} boxes, {len(diagram.icons.symbols)} icons"
              + (f", {'; '.join(problems)}" if problems else ", no box overlaps"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
