# Petstore API — Automated Tests

Проект автоматизированного тестирования REST API **Swagger Petstore V2**.

Цель проекта — проверка функциональности API, соответствия ответов документации, корректности обработки позитивных и негативных сценариев, а также взаимодействия между API-методами.
Автотесты были составлены и задокументированы в технической документации снизу (Test cases).

**API:** https://petstore.swagger.io/v2

**Swagger Documentation:** https://petstore.swagger.io/

**Test cases and Documentation, BUGS:** https://docs.google.com/spreadsheets/d/1zmEkfyt2q7v2FlZzVuqWc4Q8cLzAhaMP0MPmdJDKioI/edit?usp=sharing

**Allure отчет всех тестов, которые были выполнены локально:** https://5.35.87.160/, username: allurevieawer pass: 12345q

**Allure отчет CI/CD можно просмотреть в Github Actions, где запускается джоба с тестами марки Regression.**

**Все тесты которые не проходят помечены как pytest.mark.xfail**

## Tech Stack

| Технология | Назначение |
|---|---|
| Python 3.13 | Язык программирования |
| Pytest | Тестовый фреймворк |
| HTTPX | HTTP-клиент для взаимодействия с API |
| Pydantic | Валидация данных и моделей запросов/ответов |
| Pydantic Settings | Управление конфигурацией |
| Faker | Генерация тестовых данных |
| Allure Report | Формирование и визуализация тестовых отчётов |
| GitHub Actions | CI — автоматический запуск тестов |
| Docker | Запуск Allure Docker Service |
| Ubuntu VPS | Размещение Allure Report |
| Caddy | HTTPS и защита доступа к отчётам |

## Project Structure

```text
petstore-api-tests/
│
├── clients/
│   ├── authentication/
│   ├── pet/
│   ├── store/
│   ├── user/
│   └── ...
│
├── tests/
│   ├── test_authentication.py
│   ├── test_pet.py
│   ├── test_store.py
│   ├── test_user.py
│   └── ...
│
├── testdata/
│   └── files/
│       └── image.png
│
├── tools/
│   └── ...
│
├── .github/
│   └── workflows/
│       └── regression.yml
│
├── config.py
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Test Coverage

Автотесты охватывают основные разделы Swagger Petstore API:

- **PET** — управление питомцами: создание, получение, обновление, удаление, поиск и загрузка изображений.
- **STORE** — работа с заказами: создание, получение и удаление заказов.
- **USER** — управление пользователями: создание, получение, обновление, удаление и работа со списком пользователей.
- **AUTHENTICATION** — проверка методов авторизации и выхода из системы.

### Testing Approach

В проекте применяются следующие категории тестов:

- Functional
- Contract
- Positive / Negative
- Boundary
- Smoke
- Regression
- Integration

Для подготовки тест-кейсов выполнялась ручная проверка API с использованием Swagger UI и Postman.

## Installation

### 1. Clone repository

```bash
git clone https://github.com/Andrecle/petstore-api-tests.git
cd petstore-api-tests
```

### 2. Create virtual environment

```bash
python -m venv .venv
```

Активировать виртуальное окружение:

**Windows:**

```powershell
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment variables

Создайте файл `.env` в корне проекта.

Пример конфигурации:

```dotenv
TEST_DATA.IMAGE_PNG_FILE="./testdata/files/image.png"

HTTP_CLIENT.URL="https://petstore.swagger.io/v2"
HTTP_CLIENT.TIMEOUT=100
HTTP_CLIENT.API_KEY="special-key"
```

## Running Tests

Запустить все тесты:

```bash
pytest
```

Запустить только регрессионные тесты:

```bash
pytest -m regression
```

Запустить smoke-тесты:

```bash
pytest -m smoke
```

Запустить тесты определённого раздела:

```bash
pytest -m pet
pytest -m store
pytest -m users
pytest -m authentication
```

Запустить тесты с формированием Allure results:

```bash
pytest --alluredir=allure-results
```

## Allure Reports

Для визуализации результатов тестирования используется Allure Report.

Отчёты содержат:

- Статистику выполнения тестов.
- Passed / Failed / Broken тесты.
- Шаги выполнения тестов.
- Информацию о запросах и ответах API, добавленную в отчёт.
- Историю запусков и динамику результатов.

### Public Allure Report

**[Открыть Allure Report](https://5.35.87.160/)**

Доступ к отчёту защищён авторизацией. Учётные данные предоставляются отдельно.

### Report Infrastructure

Для публикации отчётов используется отдельный Ubuntu VPS:

- Allure Docker Service — приём результатов и генерация отчётов.
- Docker — запуск сервиса в контейнере.
- Caddy — HTTPS и Basic Authentication.
- SSH Tunnel — защищённое соединение для отправки результатов из локального окружения.

## Continuous Integration

Для автоматизации запусков используется GitHub Actions.

Workflow расположен в:

```text
.github/workflows/regression.yml
```

Регрессионные тесты запускаются автоматически при `push` в ветку `master`. Также предусмотрен ручной запуск через GitHub Actions.

В рамках CI выполняются следующие действия:

1. Получение исходного кода репозитория.
2. Установка Python.
3. Установка зависимостей.
4. Создание файла конфигурации окружения.
5. Запуск regression-тестов.
6. Сохранение Allure results в GitHub Actions Artifacts.
7. Генерация и публикация HTML-отчёта через GitHub Pages.

**GitHub Pages:** https://andrecle.github.io/petstore-api-tests/

**GitHub Actions:** https://github.com/Andrecle/petstore-api-tests/actions

## Author

Януто Андрей

telegram: @andrecles 

vk: https://vk.ru/andrecle

discord: andrecle

QA Automation project.

**Repository:** https://github.com/Andrecle/petstore-api-tests