# Data Provenance

| Field | What is recorded | Supporting source (quote or address) |
|---|---|---|
| Source and publisher | | |
| Address and date | | |
| Version | | |
| License and citation | | |
| How obtained | | |
| File facts | | |
| What it covers | | |
| Known limits | | |

<!-- BEGIN script 01 -->
## Files, sizes and checksums (written by scripts/01_download_data.py)

- Run: 2026-12-18 14:51:32 -0700
- Landing page: https://www.kaggle.com/datasets/robikscube/flight-delay-dataset-20182022
- File address: https://www.kaggle.com/api/v1/datasets/download/robikscube/flight-delay-dataset-20182022/{file name}
- No sign-in, click-through, password or key was needed. Kaggle serves each parquet file inside a zip; the script unzips it and checks the result against the zip's own CRC-32. The dictionary is served as is and checked against the server's MD5.
- Downloaded files are set to read-only.

| File | Address | Size (bytes) | SHA-256 | Check against Kaggle | Status |
|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | https://www.kaggle.com/api/v1/datasets/download/robikscube/flight-delay-dataset-20182022/Combined_Flights_2018.parquet | 225,777,898 | `03f9bfe09747752be2d1a170df4e7bf8c8be137dffcb3f4c7d43ac485782aa85` | size and CRC32 `4b37b11d` match | saved 2026-12-18 14:50:07 -0700; already present with the same checksum, not downloaded again |
| Combined_Flights_2019.parquet | https://www.kaggle.com/api/v1/datasets/download/robikscube/flight-delay-dataset-20182022/Combined_Flights_2019.parquet | 308,671,315 | `907ac5cc345dfa13dd3d66c4701cddefa664d4950c6b0c711c0ca90f1b27f96a` | size and CRC32 `f2f88c83` match | saved 2026-12-18 14:50:22 -0700; already present with the same checksum, not downloaded again |
| Combined_Flights_2020.parquet | https://www.kaggle.com/api/v1/datasets/download/robikscube/flight-delay-dataset-20182022/Combined_Flights_2020.parquet | 183,133,540 | `8a395b1f7efb3ce9abcb65005954ab4cbc6b2a3cc2e3c0e9a5561d627dd1b7d7` | size and CRC32 `6db1f7f1` match | saved 2026-12-18 14:50:32 -0700; already present with the same checksum, not downloaded again |
| Combined_Flights_2021.parquet | https://www.kaggle.com/api/v1/datasets/download/robikscube/flight-delay-dataset-20182022/Combined_Flights_2021.parquet | 243,000,818 | `0657ee63515ad12ef7781ecd9a16365e557d89fc11a530724d09bf407d523bc2` | size and CRC32 `71309fc1` match | saved 2026-12-18 14:50:41 -0700; already present with the same checksum, not downloaded again |
| Combined_Flights_2022.parquet | https://www.kaggle.com/api/v1/datasets/download/robikscube/flight-delay-dataset-20182022/Combined_Flights_2022.parquet | 149,648,506 | `89eac402d3d9b454c88597ed2b6fca1d8169738f698871ad7b20ad9fb5ca554f` | size and CRC32 `77803c6f` match | saved 2026-12-18 14:50:56 -0700; already present with the same checksum, not downloaded again |
| readme.html | https://www.kaggle.com/api/v1/datasets/download/robikscube/flight-delay-dataset-20182022/readme.html | 14,287 | `fad3cdaf98c18df228c8ff851ca586f93e235cc40fadb962e040181c3d0f3982` | size and MD5 `51d6a88121f9b07073c85c9ac1f2e261` match | saved 2026-12-18 14:50:57 -0700; already present with the same checksum, not downloaded again |

## Rows and columns (read from each file's own metadata)

Columns include `__index_level_0__`, which the data dictionary does not list. Kaggle states no exact row count; the last column is the rounded "Valid" count its Data Explorer shows for `FlightDate` in the same year's CSV file (read 2026-12-18, version 4).

| File | Rows | Columns | Kaggle page (rounded, CSV) |
|---|---|---|---|
| Combined_Flights_2018.parquet | 5,689,512 | 62 | 5.69m |
| Combined_Flights_2019.parquet | 8,091,684 | 62 | 8.09m |
| Combined_Flights_2020.parquet | 5,022,397 | 62 | 5.02m |
| Combined_Flights_2021.parquet | 6,311,871 | 62 | 6.31m |
| Combined_Flights_2022.parquet | 4,078,318 | 62 | 4.08m |
| Total | 29,193,782 | | not stated |
<!-- END script 01 -->
