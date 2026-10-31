<!-- workai:plan:update -->

## План: Светлая визуальная тема сайта

Рекомендую сделать светлую тему основной: тёплый светлый фон, тёмный контрастный текст и сдержанный тёмный акцент для кнопок. Главная страница останется с тёмной подложкой под белым текстом поверх фото — иначе потеряется читаемость; остальные страницы, меню, шапка и футер перейдут на светлую палитру.

### Проблема

Тёмная тема задана централизованно в [src/index.css](src/index.css#L9-L29), но часть цветов зашита напрямую и не реагирует на переменные. При смене палитры останутся конфликты: чёрные фоны страниц в [src/styles/global.css](src/styles/global.css#L88-L99), белый текст в [src/styles/contacts.css](src/styles/contacts.css#L8-L60), [src/styles/about.css](src/styles/about.css#L57-L141), тёмный футер в [src/styles/footer.css](src/styles/footer.css#L28-L70), тёмный блок с инвертированным логотипом в [src/styles/banquets.css](src/styles/banquets.css#L1-L15) и светлые рамки ховера `rgba(255,255,255,…)`, которые на светлом фоне станут невидимыми.

### Связанные файлы

- [src/index.css](src/index.css#L9-L29) — основная палитра; первым шагом заменяется здесь.
- [src/styles/global.css](src/styles/global.css#L88-L99) — чёрный фон страниц `--with-bg`.
- [src/styles/menu.css](src/styles/menu.css#L22-L28) — белый интро-текст меню; также тёмные заглушки и сильная тень карточек.
- [src/styles/about.css](src/styles/about.css#L57-L141) — белый текст интро, hero и loyalty-карточек.
- [src/styles/banquets.css](src/styles/banquets.css#L1-L15) — тёмный wordmark-блок и `filter: invert(1)`.
- [src/styles/contacts.css](src/styles/contacts.css#L8-L60) — белые заголовки, текст и иконки контактов.
- [src/styles/footer.css](src/styles/footer.css#L28-L70) — чёрный футер и белый текст; герой главной страницы.
- [src/styles/header.css](src/styles/header.css#L1-L9) — шапка уже на переменных, потребует минимальной проверки.

### Подход

Меняем только значения CSS-переменных и заменяем жёстко заданные цвета на переменные; разметку JSX не трогаем. Предлагаемая палитра: `--color-bg: #f7f4ef`, `--color-bg-card: #ffffff`, `--color-text: #1c1c1c`, `--color-text-muted: #6b6b6b`, `--color-border: #e5e0d8`, `--color-btn-bg: #1c1c1c`, `--color-btn-text: #ffffff`, `--color-hover-bg: #efeae2`, `--color-image-placeholder: #ece7de`. Кнопки из белых становятся тёмными, тени и бордеры — мягкими.

```mermaid
flowchart LR
    A["index.css: светлая палитра"] --> B["global.css: убрать #000 фон"]
    B --> C["about/contacts/loyalty: белый текст → переменные"]
    C --> D["banquets: убрать invert и тёмный блок"]
    D --> E["menu/footer: заглушки, тени, футер"]
    E --> F["Проверка: build + все страницы"]
```

**Шаги**
1. Заменить тёмные значения переменных в [src/index.css](src/index.css#L9-L29) на предложенную светлую палитру, включая инверсию кнопок и светлый `--color-image-placeholder`.
2. В [src/styles/global.css](src/styles/global.css#L88-L99) заменить `background-color: #000` у `.app__page--with-bg` и псевдоэлемента на `var(--color-bg)`.
3. В [src/styles/menu.css](src/styles/menu.css#L22-L28) заменить `color: #fff` интро на `var(--color-text-muted)`, а тёмные заглушки `.dish-photo__wrap--soon` и подпись `soon-label` перевести на светлые `--color-image-placeholder` и `--color-text-muted`.
4. В [src/styles/about.css](src/styles/about.css#L57-L141) заменить белые цвета интро, hero-текста, loyalty-заголовков и карточек на `var(--color-text)`/`var(--color-text-muted)`; светлые ховер-рамки `rgba(255,255,255,…)` заменить на `var(--color-border)` или `rgba(0,0,0,0.12)`.
5. В [src/styles/banquets.css](src/styles/banquets.css#L1-L15) убрать тёмный фон и `filter: invert(1)` wordmark-блока; оставить `filter: brightness(0)` для тёмного логотипа на светлом фоне и заменить белые интро на переменные.
6. В [src/styles/contacts.css](src/styles/contacts.css#L8-L60) заменить все `color: #fff` заголовков, текста, телефонов и иконок на `var(--color-text)`/`var(--color-text-muted)`.
7. В [src/styles/footer.css](src/styles/footer.css#L28-L70) заменить чёрный фон футера и белый текст на светлые переменные, а разделители `rgba(255,255,255,…)` — на `var(--color-border)`.
8. Проверить главную страницу в [src/styles/footer.css](src/styles/footer.css#L76-L115): сохранить белый текст героя поверх фото, при необходимости усилить `--color-modal-backdrop` или затемнение подложки для контраста.
9. Запустить `npm run build` и просмотреть главную, меню, о нас, банкеты и контакты на десктопе и мобильной ширине.

**Проверка**
1. `npm run build` завершается без ошибок.
2. На светлом фоне читаются меню, шапка, футер, контакты, тексты секций и состояния наведения.
3. Главная страница сохраняет белый текст поверх фото с достаточным контрастом.
4. Банкетный wordmark виден как тёмный логотип, а не белый на белом.

**Решения**
- Светлая тема становится единственной, без переключателя тёмная/светлая.
- Главная страница остаётся с тёмной подложкой под текстом — это осознанное исключение ради читаемости поверх фотографии.
- Логотипы и фотографии не меняются; корректируется только CSS-обработка (инверсия wordmark).
- Риск: пропущенный жёстко заданный цвет в отдельном компоненте (например, модальные окна) — поэтому после правок обязательна проверка всех страниц, включая мобильное меню и модальные окна.