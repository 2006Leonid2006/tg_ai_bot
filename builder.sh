#!/bin/bash

# Проверяем, переданы ли два аргумента
if [ "$#" -ne 2 ]; then
    echo "Использование: ./builder.sh <github_repo> <docker_repo>"
    exit 1
fi

GITHUB_REPO=$1
DOCKER_REPO=$2
FOLDER_NAME="cloned_repo"

echo "--- Клонирую репозиторий $GITHUB_REPO ---"
git clone https://github.com/$GITHUB_REPO.git $FOLDER_NAME

# Заходим в папку
cd $FOLDER_NAME

echo "--- Собираю Docker-образ ---"
docker build -t $DOCKER_REPO .

echo "--- Пушу образ в Docker Hub ---"
docker push $DOCKER_REPO

# Очистка: удаляем склонированную папку
cd ..
rm -rf $FOLDER_NAME

echo "--- Готово! Образ $DOCKER_REPO успешно запушен. ---"