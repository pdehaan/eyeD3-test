from datetime import datetime, timezone
import re
from typing import List

import eyed3
from eyed3 import AudioFile
from eyed3.id3.frames import ChapterFrame
from pydantic import BaseModel


class Chapter(BaseModel):
    title: str
    subtitle: str | None
    url: str | None
    time_start: int
    time_end: int


def parse_chapter(chapter: ChapterFrame):
    time_start, time_end = chapter.times
    return Chapter(
        title=str(chapter.title),
        subtitle=chapter.subtitle,
        url=chapter.user_url,
        time_start=time_start,
        time_end=time_end,
    )


def get_chapters(file) -> List[Chapter]:
    audiofile: AudioFile | None = eyed3.load(file)
    if not audiofile:
        return []
    return [parse_chapter(chap) for chap in audiofile.tag.chapters]  # type: ignore


def main():
    def ts_fmt(ts, clean=True):
        str = datetime.fromtimestamp(ts / 1000, tz=timezone.utc).strftime("%H:%M:%S")
        if clean:
            return re.sub(r"^[0:]+", "", str) or "0:00"
        return str

    meta = get_chapters(
        # "TBSP3108751498.mp3" # No chapters
        "RPP_E264_03_Jodie.eb4d28d87a35.mp3"  # Chapters
        # "default.mp3_ywr3ahjkcgo_7aa5f31fa5ec36774bb52a946942f728_33315025.mp3" # Chapters
    )
    for ch in meta:
        url = f"<{ch.url}>" if ch.url else ""
        print(f"[{ts_fmt(ch.time_start)}] {ch.title} {url}".strip())


if __name__ == "__main__":
    main()
