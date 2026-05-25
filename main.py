from src.loaders import AppleMusicLoader
from src.id_mapper import IDMapper
from src.recovery_engine import PlaylistRecoveryEngine
from src.exporters import Exporter
from src.utils import ensure_dirs


def main():
    ensure_dirs()

    DATA_DIR = 'data/Apple_Media_Services'

    loader = AppleMusicLoader(DATA_DIR)

    print('Loading Apple Music export files...')

    playlists = loader.load_playlists()
    tracks = loader.load_tracks()

    daily_history = loader.load_play_history_daily()
    track_history = loader.load_track_history()
    recent_tracks = loader.load_recently_played()

    print('Building ID maps...')

    mapper = IDMapper(tracks)

    print('Running recovery engine...')

    engine = PlaylistRecoveryEngine(
        playlists=playlists,
        mapper=mapper,
        daily_history=daily_history,
        track_history=track_history,
        recent_tracks=recent_tracks,
    )

    recovered = engine.recover()

    print('\nTop recovered tracks:\n')
    print(recovered.head(25))

    Exporter.export_csv(
        recovered,
        'outputs/recovered_tracks.csv'
    )


if __name__ == '__main__':
    main()