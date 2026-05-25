class IDMapper:
    def __init__(self, tracks):
        print(tracks[0].keys())
        self.local_to_track = {}
        self.catalog_to_track = {}

        print("Building ID maps...")

        for track in tracks:

            local_id = track.get('Track Identifier')

            catalog_id = (
                track.get('Apple Music Track Identifier')
                or track.get('Purchased Track Identifier')
            )

            # Normalize local ID
            normalized_local = self.normalize_id(local_id)

            # Normalize catalog ID
            normalized_catalog = self.normalize_id(catalog_id)

            track_data = {
                'name': track.get('Title'),

                'artist': track.get('Artist'),

                'album': track.get('Album'),

                'genre': track.get('Genre'),

                'local_id': normalized_local,

                'catalog_id': normalized_catalog,
            }

            # Store local mapping
            if normalized_local:
                self.local_to_track[
                    normalized_local
                ] = track_data

            # Store catalog mapping
            if normalized_catalog:
                self.catalog_to_track[
                    normalized_catalog
                ] = track_data

        print(
            f"Local track mappings: "
            f"{len(self.local_to_track)}"
        )

        print(
            f"Catalog track mappings: "
            f"{len(self.catalog_to_track)}"
        )

        # Debug samples
        sample_keys = list(
            self.catalog_to_track.keys()
        )[:5]

        print("Sample catalog IDs:")
        for k in sample_keys:
            print(k)

    def normalize_id(self, value):

        if value is None:
            return None

        try:
            # Handle:
            # 123456789
            # 123456789.0
            # "123456789"

            normalized = str(int(float(value)))

            return normalized

        except Exception:

            try:
                cleaned = str(value).strip()

                if cleaned.lower() in (
                    'nan',
                    'none',
                    ''
                ):
                    return None

                return cleaned

            except Exception:
                return None

    def get_by_local(self, track_id):

        normalized = self.normalize_id(track_id)

        return self.local_to_track.get(
            normalized
        )

    def get_by_catalog(self, catalog_id):

        normalized = self.normalize_id(
            catalog_id
        )

        return self.catalog_to_track.get(
            normalized
        )