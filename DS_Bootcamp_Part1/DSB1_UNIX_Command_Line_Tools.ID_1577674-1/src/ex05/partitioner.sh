#!/bin/sh

tail -n +2 ../ex03/hh_positions.csv |

while IFS= read -r line; do
    [ -z "$line" ] && continue

    date=$(echo "$line" | sed 's/^"[^"]*","\([^"]*\)T.*/\1/')

    if [ ! -f "$date.csv" ]; then
        echo '"id","created_at","name","has_test","alternate_url"' > "$date.csv"
    fi

    echo "$line" >> "$date.csv"
done