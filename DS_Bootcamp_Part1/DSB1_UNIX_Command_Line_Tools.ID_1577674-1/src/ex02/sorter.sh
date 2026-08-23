#!/bin/sh

echo '"id","created_at","name","has_test","alternate_url"' > hh_sorted.csv

tail -n +2 ../ex01/hh.csv | sort -t, -k2.2,2.24 -k1 >> hh_sorted.csv