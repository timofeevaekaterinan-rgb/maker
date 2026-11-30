# Maker — оболочка B2B-сервиса

Кликабельный прототип [Maker](https://getmaker.ru): сервис для бизнеса — соцсети и реклама в одном кабинете. Опция — работа с маркетологом или агентством: он ведёт в Maker всех своих клиентов.
Стратегия → контент-план → посты, карусели, сторис, клипы, баннеры. Всё в стиле и голосе каждого клиента.

Прототип без бэкенда. Это оболочка, которую дальше «натягивают» на реальный движок.

## Ссылки

| Что | Где |
|---|---|
| Лендинг (стартовая страница) | [landing.html](https://timofeevaekaterinan-rgb.github.io/maker/) |
| Кабинет — текущая версия: чат в колонке, создание через чат | [prototype.html](https://timofeevaekaterinan-rgb.github.io/maker/prototype.html) |
| Страница «Примеры» — макет | [examples.html](https://timofeevaekaterinan-rgb.github.io/maker/examples.html) |
| Страница «Тарифы» — макет | [pricing.html](https://timofeevaekaterinan-rgb.github.io/maker/pricing.html) |
| Видение оболочки | [vision.html](https://timofeevaekaterinan-rgb.github.io/maker/vision.html) |
| Подбор шрифтов | [font-specimen.html](https://timofeevaekaterinan-rgb.github.io/maker/font-specimen.html) |
| Презентации (PDF) | [Maker — презентация](deck/Maker%20—%20презентация.pdf) · [Maker — для компаний](deck/Maker%20—%20для%20компаний.pdf); исходники — `deck/deck.html`, `deck/b2b.html` |
| Промо-ролик | [promo/maker-promo.mp4](https://timofeevaekaterinan-rgb.github.io/maker/promo/maker-promo.mp4) |
| Обучающие ролики (21 шт., 16:9 и 9:16) | Яндекс Диск, папка «Maker — обучающие ролики»; как пересобрать — [tutorials/](tutorials/README.md) |

## Архив версий кабинета

Старые версии не удаляются: каждая лежит отдельным файлом и открывается по своей ссылке.

| Версия | Что это | Ссылка |
|---|---|---|
| v5 | 7 окт — до чата в колонке: создание в выезжающих окнах справа | [prototype-v5.html](https://timofeevaekaterinan-rgb.github.io/maker/prototype-v5.html) |
| v4 | 6 окт — до «Сборки пакета» | [prototype-v4.html](https://timofeevaekaterinan-rgb.github.io/maker/prototype-v4.html) |
| v3 | 6 окт — до чата в «Постах» | [prototype-v3.html](https://timofeevaekaterinan-rgb.github.io/maker/prototype-v3.html) |
| v2 | 5 окт — до упрощения (метка `do-uprosheniya`) | [prototype-v2.html](https://timofeevaekaterinan-rgb.github.io/maker/prototype-v2.html) |
| v1 | 1 окт — до перестройки | [prototype-v1.html](https://timofeevaekaterinan-rgb.github.io/maker/prototype-v1.html) |

Основная версия, какой она была до перехода на чат, закреплена git-меткой `do-chata`.

## Как смотреть кабинет

- **Демо-режим** — плашка «прототип · демо-режим» в правом нижнем углу. Там:
  - сценарии данных: Новый пользователь · Первые шаги · Активный · Деньги кончились;
  - системные состояния: Загрузка · Ошибка · Нет сети;
  - роль «Клиент по ссылке»;
  - «Карта состояний» — каждый экран в каждом состоянии одной кнопкой.
- **Вход** (аватар → «Выйти из кабинета»): код всегда `1234`, можно войти как новый пользователь или как пользователь с готовым кабинетом.
- **Демо-данные** — на 14 октября 2026.
- **Адрес** запоминает место: `prototype.html#/plan/t4`. Такую ссылку можно дать разработчику.

## Для разработки

- **[docs/backend/](docs/backend/README.md)** — всё для подключения бэкенда: сценарии, модель данных, предложение API, чат и агенты, интеграции, экраны, фоновые задачи, открытые вопросы. Начинать с [README](docs/backend/README.md).
- **[CLAUDE.md](CLAUDE.md)** — правила интерфейса. Компоненты, плашки, выпадашки, состояния, модель «пользователь → клиенты», выгрузка файлов. Новый экран собирается только из этих компонентов.
- **Кнопки под движок.** Где файл отдаст только движок (ролики MP4, закрывающие документы), стоит обычная кнопка с меткой `data-engine` (`clip-mp4`, `video-mp4`, `billing-doc`). Найдите их поиском по `data-engine`.
- **Выгрузка, которая уже работает в прототипе:**
  - PNG баннеров, слайдов и сторис;
  - Word — стратегия и контент-план;
  - PowerPoint и PDF — презентации;
  - CSV — журнал, расходы, отчёт;
  - ZIP-архивы.
- **[CHANGELOG.md](CHANGELOG.md)** — журнал изменений.
- **Сайт getmaker.ru** живёт в репозитории `gorbarov/maker-app` (`public/landing/`), выкатывается тегом `site-*`. Лендинг здесь — источник дизайна: новые блоки сначала собираются в `landing.html`, потом переносятся туда.

## Структура

```
landing.html         лендинг (на него ведёт index.html)
examples.html        макет страницы «Примеры»
pricing.html         макет страницы «Тарифы»
prototype.html       кабинет — один файл: разметка, стили, логика
prototype-v1…v5.html архив версий кабинета (см. «Архив версий»)
vision.html          видение оболочки
font-specimen.html   подбор шрифтов
img/                 фото и иллюстрации (intro/ — кадры заставки, shots/ — кадры клиентов)
docs/backend/        всё для подключения бэкенда
docs/макет-лендинга.png  макет, по которому свёрстан лендинг
promo/               промо-ролик и рилсы
deck/                презентации: HTML-исходники, скриншоты, PDF; сборка — node deck/pdf.js
tutorials/           обучающие ролики: сценарии и сборка (видео — на Яндекс Диске)
CLAUDE.md            правила UI
```

## Запуск локально

Можно просто открыть `landing.html` или `prototype.html` в браузере. Для выгрузки файлов лучше поднять локальный сервер:

```bash
python3 -m http.server 8000
```

и открыть http://localhost:8000.
