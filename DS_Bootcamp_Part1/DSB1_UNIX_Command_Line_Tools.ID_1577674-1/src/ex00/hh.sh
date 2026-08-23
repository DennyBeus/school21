#!/bin/sh

curl -s "https://api.hh.ru/vacancies/132084420/related_vacancies" | jq '.items' > hh.json

# не работает из-за бана от hh.ru
# hh.json взят у другого пира как образец
# curl -s "https://api.hh.ru/vacancies?text=$1&per_page=20&page=0" | jq '.items' > hh.json