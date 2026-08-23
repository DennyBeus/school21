#!/bin/sh

echo '"id","created_at","name","has_test","alternate_url"' > hh_positions.csv

# забираем данные без заголовков
tail -n +2 ../ex02/hh_sorted.csv | while IFS= read -r line; do
    [ -z "$line" ] && continue

    # извлекаем содержимое третьего поля (название вакансии)
    name=$(echo "$line" | sed 's/^"[^"]*","[^"]*","\([^"]*\)".*/\1/')

    # определяем уровень должности
    level=""
    if echo "$name" | grep -qi "junior"; then
        level="Junior"
    fi
    if echo "$name" | grep -qi "middle"; then
        if [ -n "$level" ]; then
            level="$level/Middle"
        else
            level="Middle"
        fi
    fi
    if echo "$name" | grep -qi "senior"; then
        if [ -n "$level" ]; then
            level="$level/Senior"
        else
            level="Senior"
        fi
    fi
    if [ -z "$level" ]; then
        level="-"
    fi

    # заменяем третье поле на уровень
    echo "$line" | sed 's|^\("[^"]*"\),\("[^"]*"\),"[^"]*"\(.*\)$|\1,\2,"'"$level"'"\3|'
done >> hh_positions.csv