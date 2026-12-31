#!/usr/bin/env python3
"""Build gamedata/font/arabic_glyphs.ttf, the face the Arabic pack draws with.

A pack with !font=arabic is shaped at load into Presentation Forms-B, and
font_region.c rasterises each form into a 12x16 cell with a whole-pixel advance.
Joined letters only meet if their outlines are made for that: every advance a
whole number of cell pixels, a stroke that joins leftwards inked from x = 0,
and one that joins rightwards reaching past its advance, over the next cell.
Vowel marks get cells of their own, which font_region.c stacks on a letter.
This takes the forms from an ordinary Arabic face and refits them so. Digits,
Latin and the rest of the punctuation stay Tinos, the port's own text face.

  python make_arabic_font.py --face Amiri-Bold.ttf --base Tinos-Regular.ttf \\
                             -o ../assets/gamedata/font/arabic_glyphs.ttf

Needs fonttools and uharfbuzz.
"""
import argparse
import unicodedata

import uharfbuzz as hb
from fontTools.misc.transform import Transform
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont

CAP_ROWS = 12       # font_region.c FONT_TTF_CAP_ROWS: 'H' is this tall
INK_COLS = 11       # FONT_TTF_INK_COLS: wider ink is squeezed by the drawer
DESC_ROWS = 3.2     # FONT_TTF_DESC_ROWS
PRESS_FROM = 5.0    # a form too tall for its cell gives way above this row only
OVERHANG = 1.05     # cell pixels a right-hand join runs under its neighbour
BEARING = (0.2, 0.5)    # least and most room beside an edge that does not join

NARROW = '\u0622\u0623\u0625\u0627\u060c\u061b'     # alefs and marks may take two columns
FORMS = [cp for cp in range(0xFE80, 0xFEFD) if unicodedata.decomposition(chr(cp))]
MARKS = [0x061F, 0x060C, 0x061B]    # question mark, comma, semicolon
VOWELS = [0x064B, 0x064E, 0x064F, 0x0650, 0x0651]   # fathatan, fatha, damma, kasra, shadda
VOWEL_ROWS = {0x064B: 3.0, 0x064E: 1.6, 0x064F: 3.2, 0x0650: 1.6, 0x0651: 3.0}
VOWEL_BASE = 5.0    # rows above the baseline; the game moves it to its letter

# Reh, zain and waw: the tail runs under the next letter, which a cell cannot
# do, so they are drawn narrower instead of leaving a hole there.
TAILED = {0xFEAD, 0xFEAE, 0xFEAF, 0xFEB0, 0xFEED, 0xFEEE, 0xFE85, 0xFE86}


def form_of(cp):
    if cp in MARKS:
        return 'isolated', chr(cp)
    kind, base = unicodedata.decomposition(chr(cp)).split(' ', 1)
    return kind.strip('<>'), ''.join(chr(int(x, 16)) for x in base.split())


class Source:
    def __init__(self, path, wght):
        font = TTFont(path)
        if 'fvar' in font and wght:
            from fontTools.varLib.instancer import instantiateVariableFont
            font = instantiateVariableFont(font, {'wght': wght})
            path += '.inst'
            font.save(path)
        self.glyphs = font.getGlyphSet()
        self.order = font.getGlyphOrder()
        self.cmap = font.getBestCmap()
        self.hb = hb.Font(hb.Face(hb.Blob.from_file_path(path)))

    def outline(self, cp):
        """Recorded outline, advance and which sides join, for one form."""
        kind, text = form_of(cp)
        right = kind in ('final', 'medial')
        left = kind in ('initial', 'medial')
        buf = hb.Buffer()
        buf.add_str(('\u200d' if right else '') + text + ('\u200d' if left else ''))
        buf.guess_segment_properties()
        hb.shape(self.hb, buf)
        rec = DecomposingRecordingPen(self.glyphs)
        x = 0
        for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
            glyph = self.order[info.codepoint]
            self.glyphs[glyph].draw(TransformPen(rec, Transform(1, 0, 0, 1, x + pos.x_offset, pos.y_offset)))
            x += pos.x_advance
        return rec, x, left, right

    def height(self, cp):
        pen = BoundsPen(None)
        self.outline(cp)[0].replay(pen)
        return pen.bounds[3]


class RowPen:
    """Presses what overflows the cell, above PRESS_FROM and below the baseline."""
    def __init__(self, out, down, mid, up):
        self.out, self.down, self.mid, self.up = out, down, mid, up

    def row(self, y):
        if y < 0:
            return y * self.down
        return self.mid + (y - self.mid) * self.up if y > self.mid else y

    def __getattr__(self, name):
        fn = getattr(self.out, name)
        return lambda *pts: fn(*[(x, self.row(y)) for x, y in pts])


def refit(src, cp, scale, px, tight):
    rec, adv, left, right = src.outline(cp)
    pen = BoundsPen(None)
    rec.replay(pen)
    x0, y0, x1, y1 = [v * scale for v in pen.bounds]
    adv *= scale
    # Joining sides meet at the advance box; free sides keep their own bearing.
    over = OVERHANG
    def bearing(v):
        return min(max(v, BEARING[0] * px), BEARING[1] * px)
    lsb = 0.0 if left else bearing(x0)
    start = 0.0 if left else x0
    end = adv if right else x1
    rsb = 0.0 if right else bearing(adv - x1)
    if cp in TAILED:
        lsb = 0.0
        tight *= 0.78
    body = (end - start) * tight
    cols = max(2 if form_of(cp)[1][0] in NARROW else 3, int((lsb + body + rsb) / px + 0.5))
    room = INK_COLS - (over if right else 0.0)
    cols = min(cols, int(room) if right else 12)
    ink = min(cols * px - lsb - rsb, room * px - lsb)
    kx = ink / (end - start)
    src.squeeze[cp] = kx
    top, mid = (CAP_ROWS - 0.1) * px, PRESS_FROM * px
    ku = (top - mid) / (y1 - mid) if y1 > top else 1.0
    kd = min(1.0, DESC_ROWS * px / -y0) if y0 < 0 else 1.0

    tt = TTGlyphPen(None)
    quad = Cu2QuPen(tt, 0.6, reverse_direction=False)
    shift = lsb - start * kx
    rec.replay(TransformPen(RowPen(quad, kd, mid, ku), Transform(scale * kx, 0, 0, scale, shift, 0)))
    if right or left:
        # The join itself: a bar the thickness of the face's own stroke there,
        # so the overlap is solid whatever the source's side bearings were.
        lo, hi = src.join
        lo, hi = lo * scale * (kd if lo < 0 else 1.0), hi * scale
        def bar(a, b):
            tt.moveTo((a, lo)); tt.lineTo((a, hi)); tt.lineTo((b, hi)); tt.lineTo((b, lo)); tt.closePath()
        if right:
            bar(cols * px - 0.5 * px, (cols + over) * px)
        if left:
            bar(0, 0.5 * px)
    glyph = tt.glyph()
    return glyph, cols


def refit_vowel(src, cp, px):
    rec = DecomposingRecordingPen(src.glyphs)
    src.glyphs[src.cmap[cp]].draw(rec)
    pen = BoundsPen(None)
    rec.replay(pen)
    x0, y0, x1, y1 = pen.bounds
    k = VOWEL_ROWS[cp] * px / (y1 - y0)
    tt = TTGlyphPen(None)
    quad = Cu2QuPen(tt, 0.6, reverse_direction=False)
    rec.replay(TransformPen(quad, Transform(k, 0, 0, k, -x0 * k, VOWEL_BASE * px - y0 * k)))
    return tt.glyph()


def join_band(src):
    """Top and bottom of the connecting stroke, read off the tatweel."""
    buf = hb.Buffer()
    buf.add_str('\u0640')
    buf.guess_segment_properties()
    hb.shape(src.hb, buf)
    pen = BoundsPen(src.glyphs)
    src.glyphs[src.order[buf.glyph_infos[0].codepoint]].draw(pen)
    return pen.bounds[1], pen.bounds[3]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--face', required=True)
    ap.add_argument('--base', required=True)
    ap.add_argument('--wght', type=float, default=0)
    ap.add_argument('--rows', type=float, default=11.6, help='height of alef, cell rows')
    ap.add_argument('--tight', type=float, default=1.0, help='horizontal scale of the letters')
    ap.add_argument('--name', default='SH Arabic Glyphs')
    ap.add_argument('--credit', default='')
    ap.add_argument('-o', required=True)
    a = ap.parse_args()

    src = Source(a.face, a.wght)
    src.join = join_band(src)
    src.squeeze = {}
    out = TTFont(a.base)
    cap = out['glyf'][out.getBestCmap()[ord('H')]].yMax
    px = cap / CAP_ROWS
    scale = a.rows * px / src.height(0xFE8D)

    order = out.getGlyphOrder()
    cmap = {}
    for cp in FORMS + MARKS + VOWELS:
        glyph, cols = (refit_vowel(src, cp, px), 0) if cp in VOWELS else refit(src, cp, scale, px, a.tight)
        name = 'ar%04X' % cp
        order.append(name)
        out['glyf'].glyphs[name] = glyph
        out['glyf'].glyphOrder = order
        glyph.recalcBounds(out['glyf'])
        out['hmtx'][name] = (int(round(cols * px)), glyph.xMin)
        cmap[cp] = name
    out.setGlyphOrder(order)
    for t in out['cmap'].tables:
        if t.isUnicode():
            t.cmap.update(cmap)
    # Outlines are drawn unhinted, by this port alone.
    for tag in ('GPOS', 'GSUB', 'GDEF', 'fpgm', 'prep', 'cvt ', 'gasp', 'DSIG', 'hdmx', 'LTSH', 'VDMX', 'kern'):
        if tag in out:
            del out[tag]
    for g in out['glyf'].glyphs.values():
        if hasattr(g, 'program'):
            g.removeHinting()
    names = out['name']
    for i, text in ((1, a.name), (3, a.name), (4, a.name + ' Regular'), (6, a.name.replace(' ', '') + '-Regular')):
        names.setName(text, i, 3, 1, 0x409)
    if a.credit:
        old = names.getDebugName(0) or ''
        names.setName(old + '. ' + a.credit, 0, 3, 1, 0x409)
    out.save(a.o)
    lo = min(src.squeeze, key=src.squeeze.get)
    print('narrowest form U+%04X at %.2f of its natural width' % (lo, src.squeeze[lo]))
    print('%s: %d Arabic forms, 1 px = %.2f units' % (a.o, len(FORMS), px))


if __name__ == '__main__':
    main()
