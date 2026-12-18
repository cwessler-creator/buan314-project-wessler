"""Step 01: download the raw data files and the data dictionary, and record provenance.

What it does
- Downloads Combined_Flights_2018.parquet ... Combined_Flights_2022.parquet and readme.html
  from Kaggle into data/raw/, under their original names. No sign-in, password or key is used.
- Before downloading, asks Kaggle for each file's size and checksum. A file already in
  data/raw/ with the same size and checksum is not downloaded again.
- Never edits a raw file: a file in data/raw/ that does not match Kaggle stops the script,
  and nothing is overwritten. New downloads are checked, then made read-only.
- Writes the generated section of documentation/data_provenance.md (between the
  BEGIN/END markers): addresses, date and time, sizes, checksums, rows and columns.
- Writes output/tables/01_first_five_rows.csv: the first five rows of the 2018 file.

Run from the project folder:  python3 scripts/01_download_data.py
"""
import base64
import csv
import hashlib
import io
import shutil
import stat
import sys
import tempfile
import urllib.request
import zipfile
import zlib
from datetime import datetime
from pathlib import Path

import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
TEMP = ROOT / "scratch"  # downloads land here first (ignored by Git), then move to data/raw
PROVENANCE = ROOT / "documentation" / "data_provenance.md"
FIRST_ROWS = ROOT / "output" / "tables" / "01_first_five_rows.csv"

LANDING = "https://www.kaggle.com/datasets/robikscube/flight-delay-dataset-20182022"
FILE_URL = "https://www.kaggle.com/api/v1/datasets/download/robikscube/flight-delay-dataset-20182022/{name}"
DATA_FILES = [f"Combined_Flights_{y}.parquet" for y in range(2018, 2023)]
DICTIONARY = "readme.html"
START, END = "<!-- BEGIN script 01 -->", "<!-- END script 01 -->"
# Kaggle prints no exact row count. Its Data Explorer shows, for each year's CSV file
# (Column view, FlightDate), a rounded "Valid" count. Read by hand on 2026-12-18 (version 4).
KAGGLE_SHOWN = {"Combined_Flights_2018.parquet": "5.69m", "Combined_Flights_2019.parquet": "8.09m",
                "Combined_Flights_2020.parquet": "5.02m", "Combined_Flights_2021.parquet": "6.31m",
                "Combined_Flights_2022.parquet": "4.08m"}
UA = {"User-Agent": "python-urllib (course project download script)"}


def fetch(name, extra_headers=None):
    req = urllib.request.Request(FILE_URL.format(name=name), headers={**UA, **(extra_headers or {})})
    return urllib.request.urlopen(req, timeout=300)


def local_checks(path):
    """Size, SHA-256, MD5 and CRC-32 of a file on this computer."""
    sha, md5, crc = hashlib.sha256(), hashlib.md5(), 0
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            sha.update(block)
            md5.update(block)
            crc = zlib.crc32(block, crc)
    return {"size": path.stat().st_size, "sha256": sha.hexdigest(), "md5": md5.hexdigest(), "crc32": f"{crc:08x}"}


def remote_checks(name):
    """Kaggle's size and checksum for a file, read without downloading the whole file.

    Plain files: the server's MD5 header. Zipped files: the zip's own index (last 64 KB),
    which holds the unzipped file's size and CRC-32.
    """
    with fetch(name, {"Range": "bytes=-65536"}) as r:
        if r.status != 206:
            sys.exit(f"STOP: Kaggle did not allow a partial request for {name} (status {r.status}).")
        body, headers = r.read(), r.headers
    if "zip" not in headers.get("Content-Type", ""):
        md5 = [h.split("=", 1)[1] for h in headers.get_all("x-goog-hash", []) if h.startswith("md5=")]
        if not md5:
            sys.exit(f"STOP: Kaggle gave no checksum for {name}.")
        return {"kind": "md5", "value": base64.b64decode(md5[0]).hex(),
                "size": int(headers["x-goog-stored-content-length"]), "zipped": False}
    with zipfile.ZipFile(io.BytesIO(body)) as z:  # the index alone is enough to read
        info = {i.filename: i for i in z.infolist()}.get(name)
    if info is None:
        sys.exit(f"STOP: the zip Kaggle serves for {name} does not contain {name}.")
    return {"kind": "crc32", "value": f"{info.CRC:08x}", "size": info.file_size, "zipped": True}


def matches(local, remote):
    return local["size"] == remote["size"] and local[remote["kind"]] == remote["value"]


def download(name, remote):
    """Download to a temporary folder, unzip if needed, check, then move into data/raw."""
    TEMP.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=TEMP) as tmp:
        got = Path(tmp) / "download"
        with fetch(name) as r, got.open("wb") as fh:
            shutil.copyfileobj(r, fh, 1 << 20)
        if remote["zipped"]:
            plain = Path(tmp) / "plain"
            with zipfile.ZipFile(got) as z, z.open(name) as src, plain.open("wb") as dst:
                shutil.copyfileobj(src, dst, 1 << 20)
            got = plain
        checks = local_checks(got)
        if not matches(checks, remote):
            sys.exit(f"STOP: the download of {name} does not match Kaggle's checksum. Nothing was saved.")
        target = RAW / name
        if target.exists():
            sys.exit(f"STOP: {name} appeared in data/raw during the download. Nothing was overwritten.")
        shutil.move(str(got), target)
    target.chmod(stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)  # read-only: raw files are never edited
    return checks


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    started = datetime.now().astimezone()
    records = []
    for name in [*DATA_FILES, DICTIONARY]:
        path, remote = RAW / name, remote_checks(name)
        if path.exists():
            checks = local_checks(path)
            if not matches(checks, remote):
                sys.exit(f"STOP: data/raw/{name} differs from the file on Kaggle. Nothing was overwritten.")
            saved = datetime.fromtimestamp(path.stat().st_mtime).astimezone()
            action = f"saved {saved:%Y-%m-%d %H:%M:%S %z}; already present with the same checksum, not downloaded again"
        else:
            print(f"downloading {name} ...", flush=True)
            checks = download(name, remote)
            action = f"downloaded {datetime.now().astimezone():%Y-%m-%d %H:%M:%S %z}"
        records.append((name, checks, remote, action))
        print(f"{name}: {checks['size']:,} bytes; size and {remote['kind'].upper()} match Kaggle; {action}")

    shape = {}
    for name in DATA_FILES:
        meta = pq.ParquetFile(RAW / name).metadata
        shape[name] = (meta.num_rows, meta.num_columns)
        print(f"{name}: {meta.num_rows:,} rows, {meta.num_columns} columns")
    total = sum(r for r, _ in shape.values())
    print(f"Total: {total:,} rows")

    out = [START, "## Files, sizes and checksums (written by scripts/01_download_data.py)", "",
           f"- Run: {started:%Y-%m-%d %H:%M:%S %z}",
           f"- Landing page: {LANDING}",
           f"- File address: {FILE_URL.format(name='{file name}')}",
           "- No sign-in, click-through, password or key was needed. Kaggle serves each parquet file "
           "inside a zip; the script unzips it and checks the result against the zip's own CRC-32. "
           "The dictionary is served as is and checked against the server's MD5.",
           "- Downloaded files are set to read-only.", "",
           "| File | Address | Size (bytes) | SHA-256 | Check against Kaggle | Status |",
           "|---|---|---|---|---|---|"]
    for name, c, remote, action in records:
        out.append(f"| {name} | {FILE_URL.format(name=name)} | {c['size']:,} | `{c['sha256']}` | "
                   f"size and {remote['kind'].upper()} `{remote['value']}` match | {action} |")
    out += ["", "## Rows and columns (read from each file's own metadata)", "",
            "Columns include `__index_level_0__`, which the data dictionary does not list. "
            "Kaggle states no exact row count; the last column is the rounded \"Valid\" count its Data "
            "Explorer shows for `FlightDate` in the same year's CSV file (read 2026-12-18, version 4).", "",
            "| File | Rows | Columns | Kaggle page (rounded, CSV) |", "|---|---|---|---|"]
    out += [f"| {n} | {r:,} | {c} | {KAGGLE_SHOWN[n]} |" for n, (r, c) in shape.items()]
    out += [f"| Total | {total:,} | | not stated |", END]

    text = PROVENANCE.read_text()
    block = "\n".join(out)
    if START in text:
        head, rest = text.split(START, 1)
        text = head + block + rest.split(END, 1)[1]
    else:
        text = text.rstrip("\n") + "\n\n" + block + "\n"
    PROVENANCE.write_text(text)

    first = pq.ParquetFile(RAW / DATA_FILES[0]).iter_batches(batch_size=5).__next__().to_pylist()
    FIRST_ROWS.parent.mkdir(parents=True, exist_ok=True)
    with FIRST_ROWS.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(first[0]))
        w.writeheader()
        w.writerows(first)
    print(f"Wrote {PROVENANCE.relative_to(ROOT)} and {FIRST_ROWS.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
