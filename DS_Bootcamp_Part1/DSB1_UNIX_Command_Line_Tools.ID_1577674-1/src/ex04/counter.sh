#!/bin/sh

echo '"name","count"' > hh_uniq_positions.csv

# объявляем счётчики
j_count=0
m_count=0
s_count=0

tmpfile=$(mktemp) # создаю временный файл для хранения значений переменных
tail -n +2 ../ex03/hh_positions.csv > "$tmpfile"

while IFS= read -r line; do
    [ -z "$line" ] && continue

    # извлекаем содержимое третьего поля (название вакансии)
    name=$(echo "$line" | sed 's/^"[^"]*","[^"]*","\([^"]*\)".*/\1/')

    # увеличиваем счётчики
    if echo "$name" | grep -qi "junior"; then
        j_count=$((j_count + 1))
    fi
    if echo "$name" | grep -qi "middle"; then
        m_count=$((m_count + 1))
    fi
    if echo "$name" | grep -qi "senior"; then
        s_count=$((s_count + 1))
    fi
done < "$tmpfile" # достаю данные здесь чтобы переменные счётчиков сохранялись

rm "$tmpfile"

# записываем в таблицу данные перед сортировкой
echo "\"Senior\","$s_count"" >> hh_uniq_positions.csv
echo "\"Middle\","$m_count"" >> hh_uniq_positions.csv
echo "\"Junior\","$j_count"" >> hh_uniq_positions.csv

# сортируем данные
tail -n +2 hh_uniq_positions.csv | sort -t',' -k2 -rn > tmp.csv
echo '"name","count"' > hh_uniq_positions.csv
cat tmp.csv >> hh_uniq_positions.csv
rm tmp.csv