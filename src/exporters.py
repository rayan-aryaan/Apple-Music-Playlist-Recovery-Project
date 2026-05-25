from pathlib import Path


class Exporter:
    @staticmethod
    def export_csv(df, output_path):
        output_path = Path(output_path)

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        df.to_csv(output_path, index=False)

        print(f'Exported: {output_path}')