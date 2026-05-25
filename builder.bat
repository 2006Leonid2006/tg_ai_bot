@echo off
set GITHUB_REPO=%1
set DOCKER_REPO=%2

echo Клонирую репозиторий %GITHUB_REPO%...
git clone https://github.com/%GITHUB_REPO%.git cloned_repo

cd cloned_repo

echo Собираю Docker-образ %DOCKER_REPO%...
docker build -t %DOCKER_REPO% .

echo Пушу образ в Docker Hub...
docker push %DOCKER_REPO%

cd ..
echo Очистка...
rmdir /s /q cloned_repo

echo Готово!