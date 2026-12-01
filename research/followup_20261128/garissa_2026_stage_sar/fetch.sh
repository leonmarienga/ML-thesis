#!/usr/bin/env bash
set -euo pipefail
base=https://ihp-wins.unesco.org/dataset
fetch(){ curl -fLsS --max-time 50 --max-filesize "$3" "$base/$2" -o "$1"; }
fetch stage.csv cee6bedd-d496-4295-84a6-ae82c6d3e382/resource/82ccf686-008d-4375-96f2-b2a633a1adf6/download/tana_river_stage.csv 2000000
fetch qc.csv cee6bedd-d496-4295-84a6-ae82c6d3e382/resource/4bec9bd9-25d9-4737-b25c-d710ce224c9d/download/qc_log.csv 2000000
fetch flood.tif 5d2c4eb0-200e-45d0-912b-a54ea89d9729/resource/77174ec7-c31f-49df-85db-bc2841198817/download/flood_mask_diff_3db_cog_nn.tif 37000000
