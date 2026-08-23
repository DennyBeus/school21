#!/bin/sh

echo '"id","created_at","name","has_test","alternate_url"' > final.csv

for file in *.csv; do
    if [ "$file" != "final.csv" ]; then
        tail -n +2 "$file" |
        while IFS= read -r line; do
            [ -z "$line" ] && continue

            echo "$line" >> final.csv
        done
    fi
done