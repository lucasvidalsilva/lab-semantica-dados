"""Geração local; nenhum argumento aceita SQL ou conexão externa."""

import argparse
from pathlib import Path

from lab_semantica.artifacts import canonical_json, write_artifacts
from lab_semantica.data import DEFAULT_SEED, generate_dataset, minimal_fixture


def main() -> None:
    parser = argparse.ArgumentParser(description="Reproduz dados sintéticos e oráculo local")
    parser.add_argument("--dataset", choices=("fixture", "generated"), required=True)
    parser.add_argument(
        "--output", type=Path, required=True, help="Diretório novo, sem sobrescrita"
    )
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    parser.add_argument("--extra-orders", type=int, default=100)
    args = parser.parse_args()
    if args.extra_orders < 0:
        parser.error("--extra-orders deve ser não negativo")
    if args.dataset == "fixture" and (args.seed != DEFAULT_SEED or args.extra_orders != 100):
        parser.error("--seed e --extra-orders personalizados exigem --dataset generated")
    dataset = (
        minimal_fixture()
        if args.dataset == "fixture"
        else generate_dataset(args.seed, args.extra_orders)
    )
    try:
        manifest = write_artifacts(
            dataset,
            args.output,
            args.dataset,
            args.seed if args.dataset == "generated" else None,
            args.extra_orders if args.dataset == "generated" else 0,
        )
    except FileExistsError:
        parser.error("--output já existe; escolha um diretório novo")
    print(canonical_json(manifest), end="")


if __name__ == "__main__":
    main()
