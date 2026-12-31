/* SPDX-License-Identifier: GPL-3.0-or-later */
/*
 * lang_ar_pack.c -- a !font=arabic pack's text -> the bytes the game draws.
 *
 * The pack holds ordinary Arabic in reading order. The game's drawers go
 * through one glyph per byte, so each line is joined and ordered here, once, at
 * load, and every form becomes the byte of its own cell (s_FontLayout_Arabic in
 * font_region.c). Messages, notes and descriptions are drawn right to left, so
 * their text and codes keep the order they are written in. A label is drawn
 * left to right from where the English one starts: its line is turned round,
 * with the ending codes after it and each colour still on its own words.
 */
#include "lang_ar.h"
#include "lang_quick.h"

#include <string.h>

#define LINE_MAX_CPS LANG_VISUAL_MAX
#define CODES_MAX    128

typedef struct
{
    char*  p;
    size_t left; /* room still free, less the terminator */
} s_Out;

static void OutPut(s_Out* o, char c)
{
    if (o->left > 0)
    {
        *o->p++ = c;
        o->left--;
    }
}

static void OutText(s_Out* o, const char* s, int n)
{
    int i;

    for (i = 0; i < n; i++)
        OutPut(o, s[i]);
}

static void OutColour(s_Out* o, char colour)
{
    OutText(o, "~C", 2);
    OutPut(o, colour);
    OutPut(o, ' ');
}

/* The atlas cell byte of a shaped codepoint, 0 for one it has no cell for. */
static unsigned char CellByte(unsigned int cp)
{
    if (cp >= 0xFE80 && cp <= 0xFEFC)
        return (unsigned char)(0x80 + (cp - 0xFE80));
    switch (cp)
    {
        case 0x0621: return 0x80; /* joins nothing, so it is never shaped */
        case 0x061F: return 0xFD;
        case 0x060C: return 0xFE;
        case 0x061B: return 0xFF;
        case '%':
        case 0x066A: return 0x7F;
        case 0x201C: return '['; /* the game's font has its quotes there */
        case 0x201D: return ']';
        case 0x2018:
        case 0x2019: return '\'';
        case 0x2013: return '-';
        case 0x2014: return '=';
        case '!':
        case '&':    return (unsigned char)cp;
        case 0x064B: return AR_PACK_MARK_FATHATAN;
        case 0x0651: return AR_PACK_MARK_SHADDA;
        case 0x064E: return AR_PACK_MARK_FATHA;
        case 0x064F: return AR_PACK_MARK_DAMMA;
        case 0x0650: return AR_PACK_MARK_KASRA;
        case AR_PACK_MARK_FATHATAN: /* their cells hold the marks */
        case AR_PACK_MARK_SHADDA:
        case AR_PACK_MARK_FATHA:
        case AR_PACK_MARK_DAMMA:
        case AR_PACK_MARK_KASRA: return 0;
        default:     break;
    }
    return (cp >= 0x27 && cp < 0x7E) ? (unsigned char)cp : 0;
}

/* Length of the message code at `s` ("~N", "~C2", "~J0(1.5)"), 0 if none. */
static int CodeLength(const char* s)
{
    int n = 2;

    if (s[0] != '~' || s[1] < 'A' || s[1] > 'Z')
        return 0;
    if (s[1] == 'N' || s[1] == 'E' || s[1] == 'P')
        return n;
    if (s[n] >= '0' && s[n] <= '9')
        n++;
    if (s[n] == '(')
    {
        const char* close = strchr(s + n, ')');

        if (close != NULL)
            n = (int)(close + 1 - s);
    }
    return n;
}

static int IsMark(unsigned int cp)
{
    return cp >= 0x064B && cp <= 0x0652;
}

/* One run of one colour, its first byte the end it is drawn from. The drawers
 * put a mark on the letter before it, whichever way they go. */
static void OutRun(s_Out* o, const unsigned int* cps, int n, int rtl)
{
    unsigned int visual[LINE_MAX_CPS];
    const int    count = Pc_LangVisualLine(cps, n, visual, 1);
    int          i;

    for (i = 0; i < count; i++)
    {
        const int     at = rtl ? count - 1 - i : i;
        unsigned char b;

        if (!rtl && IsMark(visual[at]) && at + 1 < count)
        {
            b = CellByte(visual[at + 1]);
            if (b != 0)
                OutPut(o, (char)b);
            i++;
        }
        b = CellByte(visual[at]);
        if (b != 0)
            OutPut(o, (char)b);
    }
}

static void OutLine(s_Out* o, const unsigned int* cps, const char* colours, int n, char* colour, char endColour)
{
    int end = n;

    /* Right to left: the last words of the line are the first ones drawn. */
    while (end > 0)
    {
        int start = end - 1;

        while (start > 0 && colours[start - 1] == colours[end - 1])
            start--;
        if (colours[start] != *colour)
        {
            *colour = colours[start];
            OutColour(o, *colour);
        }
        OutRun(o, cps + start, end - start, 0);
        end = start;
    }
    if (endColour != *colour)
    {
        *colour = endColour;
        OutColour(o, endColour);
    }
}

size_t Pc_LangArPackText(const char* in, char* out, size_t outSize, e_ArPackText kind)
{
    unsigned int cps[LINE_MAX_CPS];
    char         colours[LINE_MAX_CPS];
    char         after[CODES_MAX];
    const int    rtl       = kind != AR_PACK_LABEL;
    s_Out        o;
    int          n         = 0;
    int          afterLen  = 0;
    int          quoteOpen = 0;
    int          joined    = 0; /* the last thing read was drawn text */
    int          space     = 0;
    char         colour    = '7'; /* in force in `out` */
    char         current   = '7'; /* in force in `in` */

    if (outSize == 0)
        return 0;
    o.p    = out;
    o.left = outSize - 1;
    if (kind == AR_PACK_BLOCK)
        OutPut(&o, AR_PACK_RTL);

    for (;;)
    {
        const int    code    = CodeLength(in);
        const int    isBreak = code != 0 && (in[1] == 'N' || in[1] == 'P');
        unsigned int cp;

        if (*in == '\0' || *in == '\n' || isBreak || (rtl && code != 0))
        {
            if (rtl)
                OutRun(&o, cps, n, 1);
            else
                OutLine(&o, cps, colours, n, &colour, current);
            OutText(&o, after, afterLen);
            n = afterLen = joined = space = 0;
            if (*in == '\0')
                break;
            if (code != 0)
            {
                /* The drawer takes the byte after a code as its argument. */
                OutText(&o, in, code);
                OutPut(&o, ' ');
                in += code;
            }
            else
            {
                OutPut(&o, *in++);
            }
            continue;
        }

        if (code != 0)
        {
            if (in[1] == 'C' && code == 3)
            {
                current = in[2];
            }
            else if (n == 0)
            {
                OutText(&o, in, code);
                OutPut(&o, ' ');
            }
            else if (afterLen + code + 1 <= CODES_MAX)
            {
                memcpy(after + afterLen, in, (size_t)code);
                afterLen         += code;
                after[afterLen++] = ' ';
            }
            in    += code;
            joined = space = 0;
            continue;
        }

        if (*in == ' ' || *in == '\t' || *in == '\r')
        {
            space = (*in == ' ');
            in++;
            continue;
        }

        cp = Pc_LangUtf8Next(&in);
        if (cp == '"')
        {
            cp        = quoteOpen ? 0x201C : 0x201D;
            quoteOpen = !quoteOpen;
        }
        else if (cp == 0xAB || cp == 0x201C)
            cp = 0x201D; /* a quote opens on the right */
        else if (cp == 0xBB || cp == 0x201D)
            cp = 0x201C;
        else if (cp >= 0x0660 && cp <= 0x0669)
            cp = '0' + (cp - 0x0660);

        if (joined && space && n < LINE_MAX_CPS)
        {
            cps[n]       = '_';
            colours[n++] = current;
        }
        if (n < LINE_MAX_CPS)
        {
            cps[n]       = cp;
            colours[n++] = current;
        }
        joined = 1;
        space  = 0;
    }

    *o.p = '\0';
    return (size_t)(o.p - out);
}
