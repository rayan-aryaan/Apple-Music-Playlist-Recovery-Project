from collections import defaultdict
import pandas as pd
from tqdm import tqdm

from src.scoring import RecoveryScorer


class PlaylistRecoveryEngine:
    def __init__(
        self,
        playlists,
        mapper,
        daily_history,
        track_history,
        recent_tracks,
    ):
        self.playlists = playlists
        self.mapper = mapper
        self.daily_history = daily_history
        self.track_history = track_history
        self.recent_tracks = recent_tracks

    def find_rap_playlists(self):
        return [
            p for p in self.playlists
            if 'rap' in p.get('Title', '').lower()
        ]

    def build_rap_universe(self):
        rap_playlists = self.find_rap_playlists()

        current_playlist = None
        all_track_ids = set()

        for playlist in rap_playlists:
            ids = set(
                playlist.get('Playlist Item Identifiers', [])
            )

            all_track_ids.update(ids)

            if playlist.get('Title', '').lower() == 'rap':
                current_playlist = ids

        return current_playlist, all_track_ids

    def get_track_objects(self, track_ids):
        tracks = []

        for track_id in track_ids:
            t = self.mapper.get_by_local(track_id)

            if t:
                tracks.append(t)

        return tracks

    def recover(self):
        current_rap_ids, historical_rap_ids = (
            self.build_rap_universe()
        )

        rap_tracks = self.get_track_objects(historical_rap_ids)

        scorer = RecoveryScorer()
        scorer.build_profile(rap_tracks)

        candidate_scores = defaultdict(int)
        candidate_reasons = defaultdict(list)
        candidate_tracks = {}

        print('Scanning play history...')

        for _, row in tqdm(
                self.daily_history.iterrows(),
                total=len(self.daily_history)
        ):

            catalog_id = row.get(
                'Track Identifier'
            )

            track = self.mapper.get_by_catalog(catalog_id)

            if not track:
                continue

            local_id = track.get('local_id')

            # Skip songs already in current Rap playlist
            if local_id in current_rap_ids:
                continue

            play_count = row.get('Play Count', 0)

            score, reasons = scorer.score_track(
                track=track,
                play_count=play_count,
                repeat_days=1,
                near_rap=True,
                old_playlist=(local_id in historical_rap_ids),
            )

            key = (
                track.get('name'),
                track.get('artist')
            )

            candidate_scores[key] += score
            candidate_reasons[key].extend(reasons)
            candidate_tracks[key] = track

        results = []

        for key, score in candidate_scores.items():

            track = candidate_tracks[key]

            genre = (track.get('genre') or '').strip()

            if genre != 'Hip-Hop/Rap':
                continue

            artist = (
                    track.get('artist') or ''
            ).strip().lower()

            # Desi hip-hop blacklist
            blocked_artists = [
                'karan aujla',
                'sidhu moose wala',
                'shubh',
                'divine',
                'raftaar',
                'badshah',
                'ikka',
                'mc stan',
                'seedhe maut',
                'kr$na',
                'dhanda nyoliwala',
                'sultaan',
                'talha anjum',
                'taalwinder',
                'yung sammy',
                'ap dhillon',
                'fotty seven',
                'gaush',
                'j trix',
                'navaan sandhu',
                'prabh singh',
                'shah rule'

            ]

            if any(
                    blocked in artist
                    for blocked in blocked_artists
            ):
                continue


            results.append({
                'artist': track.get('artist'),
                'album': track.get('album'),
                'song': track.get('name'),
                'genre': track.get('genre'),
                'score': score,
                'reasons': '; '.join(
                    list(set(candidate_reasons[key]))
                )
            })

        results = sorted(
            results,
            key=lambda x: (
                x['artist'] or '',
                x['album'] or '',
                -x['score']
            )
        )

        return pd.DataFrame(results)