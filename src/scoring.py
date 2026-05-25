from collections import Counter


class RecoveryScorer:
    def __init__(self):
        self.artist_counter = Counter()
        self.genre_counter = Counter()

    def build_profile(self, rap_tracks):
        for track in rap_tracks:
            artist = track.get('artist')
            genre = track.get('genre')

            if artist:
                self.artist_counter[artist] += 1

            if genre:
                self.genre_counter[genre] += 1

    def score_track(
        self,
        track,
        play_count=0,
        repeat_days=0,
        near_rap=False,
        old_playlist=False,
    ):
        score = 0
        reasons = []

        score += play_count * 2

        if play_count > 5:
            reasons.append(f'Played {play_count} times')

        score += repeat_days * 4

        if repeat_days:
            reasons.append(f'Played across {repeat_days} days')

        if near_rap:
            score += 15
            reasons.append('Played near Rap playlist songs')

        if old_playlist:
            score += 50
            reasons.append('Found in older Rap playlist')

        artist = track.get('artist')
        genre = track.get('genre')

        if artist in self.artist_counter:
            boost = self.artist_counter[artist] * 2
            score += boost
            reasons.append('Artist heavily represented')

        if genre in self.genre_counter:
            boost = self.genre_counter[genre]
            score += boost

        return score, reasons