from pathlib import Path
import pandas as pd
import json
import zipfile


class AppleMusicLoader:
    def __init__(self, data_dir: str):
        self.data_dir = Path(data_dir)

    def _load_zipped_json(self, filename: str):
        path = self.data_dir / filename

        with zipfile.ZipFile(path, 'r') as z:
            inner = z.namelist()[0]

            with z.open(inner) as f:
                return json.load(f)

    def load_playlists(self):
        return self._load_zipped_json(
            'Apple Music Library Playlists.json.zip'
        )

    def load_tracks(self):
        return self._load_zipped_json(
            'Apple Music Library Tracks.json.zip'
        )

    def load_play_history_daily(self):
        return pd.read_csv(
            self.data_dir / 'Apple Music - Play History Daily Tracks.csv'
        )

    def load_track_history(self):
        return pd.read_csv(
            self.data_dir / 'Apple Music - Track Play History.csv'
        )

    def load_recently_played(self):
        return pd.read_csv(
            self.data_dir / 'Apple Music - Recently Played Tracks.csv'
        )

    def load_container_details(self):
        return pd.read_csv(
            self.data_dir / 'Apple Music - Container Details.csv'
        )