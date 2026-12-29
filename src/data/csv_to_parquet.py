"""Convierte a Parquet todos los CSV de una carpeta, manteniendo las subcarpetas.

Uso:
    uv run python src/data/csv_to_parquet.py ENTRADA SALIDA [--sep ";"] [--text col1 col2]
"""

import argparse
from pathlib import Path

import pyarrow as pa
import pyarrow.csv as pv
import pyarrow.parquet as pq


def read_csv(path: Path, sep: str = ",", text_columns: list[str] | None = None) -> pa.Table:
    """Lee un CSV deduciendo los tipos a partir del archivo completo."""
    table = pv.read_csv(
        path,
        parse_options=pv.ParseOptions(delimiter=sep, newlines_in_values=True),
        # Solo el campo vacío es nulo: "NA" puede ser un código válido.
        convert_options=pv.ConvertOptions(
            column_types={c: pa.string() for c in text_columns or []},
            null_values=[""],
            strings_can_be_null=True,
        ),
    )
    # Fechas sin hora a timestamp, para que pandas las lea como datetime.
    schema = pa.schema(
        [
            pa.field(f.name, pa.timestamp("s") if pa.types.is_date(f.type) else f.type)
            for f in table.schema
        ]
    )
    return table.cast(schema)


def main() -> None:
    parser = argparse.ArgumentParser(description="Convierte los CSV de una carpeta a Parquet.")
    parser.add_argument("input", type=Path, help="carpeta con los CSV")
    parser.add_argument("output", type=Path, help="carpeta de destino")
    parser.add_argument("--sep", default=",", help="separador de columnas (por defecto: coma)")
    parser.add_argument(
        "--text",
        nargs="+",
        default=[],
        metavar="COL",
        help="columnas que se leen como texto, p. ej. códigos con ceros a la izquierda",
    )
    args = parser.parse_args()

    # Los archivos "._*" son metadatos de macOS, no CSV.
    sources = sorted(p for p in args.input.rglob("*.csv") if not p.name.startswith("._"))
    if not sources:
        parser.error(f"no hay CSV en {args.input}")

    for src in sources:
        dst = args.output / src.relative_to(args.input).with_suffix(".parquet")
        dst.parent.mkdir(parents=True, exist_ok=True)
        table = read_csv(src, args.sep, args.text)
        tmp = dst.with_suffix(".tmp")
        pq.write_table(table, tmp, compression="zstd")
        tmp.replace(dst)
        print(f"{dst}: {table.num_rows:,} filas, {dst.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
