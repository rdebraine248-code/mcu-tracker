# New York's own building records (NYC Open Data, "Building Footprints"), for sat.py: bash fetch.sh DIR
cd "$1" || exit 1; q(){ curl -sS -m 110 -G "https://data.cityofnewyork.us/resource/5zhs-2jue.json" --data-urlencode "\$select=the_geom,height_roof,ground_elevation,bin" --data-urlencode "\$where=within_circle(the_geom,$2,$3,$4) AND height_roof>$5" --data-urlencode '$limit=50000' -o $1.json -w "$1 %{http_code} %{size_download}\n"; }
q midtown 40.7540 -73.9765 1500 8 & q village 40.7291 -74.0005 420 3 & q kitchen 40.7625 -73.9905 600 3 & q wide 40.7560 -73.9800 4200 24 & wait
