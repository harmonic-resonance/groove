"""
harmonic_resonance.groove - Study of groove mechanics and multitrack stem manager.
"""

from .audacity import (
    calculate_relative_offsets,
    extract_offsets_from_aup4,
    generate_launch_script,
    get_audio_duration,
    launch_audacity,
    open_song_in_audacity,
    pad_song_tracks,
    pad_track_audio,
)
from .catalog import (
    CATALOG,
    GrooveAnalysis,
    Song,
    Stem,
    get_song,
    list_songs,
    load_song_tracks,
    load_sources_from_csv,
    load_tracks_from_csv,
    save_song_tracks,
    save_sources_to_csv,
)
from .context import (
    GrooveContext,
    Scope,
    detect_context,
)
from .downloader import (
    download_song_stems,
    download_stem,
)
from .study import (
    get_groove_study,
)

__version__ = "0.1.0"

__all__ = [
    "CATALOG",
    "GrooveAnalysis",
    "GrooveContext",
    "Scope",
    "Song",
    "Stem",
    "__version__",
    "calculate_relative_offsets",
    "detect_context",
    "download_song_stems",
    "download_stem",
    "extract_offsets_from_aup4",
    "generate_launch_script",
    "get_audio_duration",
    "get_groove_study",
    "get_song",
    "launch_audacity",
    "list_songs",
    "load_song_tracks",
    "load_sources_from_csv",
    "load_tracks_from_csv",
    "open_song_in_audacity",
    "pad_song_tracks",
    "pad_track_audio",
    "save_song_tracks",
    "save_sources_to_csv",
]
