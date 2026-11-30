"""bidscreens list|bids|screens ...

  bidscreens list    --kw 교복 --from 2018-07-01 --to 2025-12-31   notices whose bids were opened
  bidscreens bids    --kw 교복 [--keys order.txt] [--max 800]       every bidder's bid per notice
  bidscreens screens --kw 교복 --cases cases/school_uniform.json    screens, case labels, AUC report
"""
import sys


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__.strip())
        return
    if argv[0] in ("list", "bids"):
        from .collect import main as collect_main
        collect_main(argv)
    elif argv[0] == "screens":
        from .validate import main as screens_main
        screens_main(argv[1:])
    else:
        raise SystemExit(f"unknown command {argv[0]!r}; use list, bids or screens")


if __name__ == "__main__":
    main()
