"""Reads pages/tr/<folder>.txt: English line, translated line, blank line."""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
MARKUP = re.compile(r"<[^>]+>|\{\w+\}|&(?:amp|lt|gt);")


def markup(text):
    return sorted(MARKUP.findall(text))


class Table:
    """table(english) gives the translation. Stops the build if there is none."""

    def __init__(self, folder):
        self.folder, self.map, self.used = folder, None, set()
        if not folder:
            return
        self.map = {}
        for block in (HERE / f"{folder}.txt").read_text(encoding="utf-8").strip().split("\n\n"):
            lines = block.split("\n")
            if len(lines) != 2 or not lines[1].strip():
                raise SystemExit(f"[{folder}] expected an English line and its translation: {block[:120]!r}")
            en, text = lines
            # &amp; may become a word ("und"), so only tags and {placeholders} must match
            tags = [[t for t in markup(x) if not t.startswith("&")] for x in lines]
            if tags[0] != tags[1]:
                raise SystemExit(f"[{folder}] tags differ: {en[:80]!r}")
            self.map[en] = text

    def __call__(self, en):
        self.used.add(en)
        if self.map is None:
            return en
        if en not in self.map:
            raise SystemExit(f"[{self.folder}] no translation in pages/tr/{self.folder}.txt for: {en!r}")
        return self.map[en]

    def finish(self):
        for en in (self.map or {}):
            if en not in self.used and en not in (SUPPORT_LINE, SUPPORT_LINE_BASIC):
                print(f"[{self.folder}] no longer used: {en[:70]!r}")


# Used by i18n/build.py, for the links on the translated support pages.
SUPPORT_LINE = ("Looking for how something works? Try the <a href=\"help/\">Help guides</a>, "
                "or see <a href=\"whats-new/\">what's new</a> in the latest version.")
SUPPORT_LINE_BASIC = "New here, or something isn't working? Try the <a href=\"help/\">Help page</a>."
