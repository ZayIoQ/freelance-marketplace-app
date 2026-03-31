# 🚀 Freelance Hub — Marketplace System

Современная система управления товарами для фриланс-биржи. Проект построен на микросервисной архитектуре с использованием Docker и разделением на Backend (FastAPI) и Frontend (Vue.js).

## 🛠 Стек технологий

* **Backend:** Python 3.10+, FastAPI, Pydantic (валидация данных).
* **Frontend:** Vue.js 3, Vite, Axios.
* **Database:** PostgreSQL (через SQLAlchemy ORM).
* **DevOps:** Docker, Docker Compose.

## 🌟 Основные возможности

* **Управление товарами:** Добавление товаров с валидацией цен (Robux / USDT).
* **Динамический интерфейс:** Модальные окна для создания записей без перезагрузки страницы.
* **Валидация:** Строгая проверка типов данных на стороне сервера с помощью схем Pydantic.
* **Контейнеризация:** Весь проект запускается одной командой.

## 🚀 Как запустить проект локально

Убедитесь, что у вас установлен **Docker** и **Docker Compose**.

1. Клонируйте репозиторий:
   ```bash
   git clone [https://github.com/ZayIoQ/freelance-hub.git](https://github.com/ZayIoQ/freelance-hub.git)
   cd freelance-hub

2. Запустите контейнеры:
   **docker-compose up --build**

3. Откройте приложение:
   **Frontend: http://localhost:5173 (или ваш порт)**
   **API Docs (Swagger): http://localhost:8000/docs**

## 📂 Структура проекта
**/Freelance_hub — логика бэкенда (модели, схемы, роуты).**

**/frontend — клиентская часть на Vue.js.**

**docker-compose.yml — конфигурация оркестрации сервисов.**
