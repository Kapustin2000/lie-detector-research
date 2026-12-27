# lie-detector-research

**Русский** · [English](#english)

## РУССКАЯ ВЕРСИЯ

<img src="assets/banner.ru.svg" alt="lie-detector-research: полиграфологу нужен ассистент, а не AI-детектор лжи" width="100%">

Исследование для практикующего полиграфолога в Одессе: стоит ли делать
AI-продукт в области детекции лжи, какой именно, для какого рынка и из чего
его собирать.

**Статус на 27.12.2026:** исследование завершено. Итоговый отчёт готов на
русском и английском. Выводы не проверены на практике: план проверки на
2–4 недели описан, но не выполнен, а ответы заказчика на ключевые вопросы
не получены.

### С чего начать

| Если нужно | Читать |
|---|---|
| Весь вывод за пять минут | [Итоговый отчёт, раздел 1 «Резюме»](reports/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82.md) |
| Сравнение 14 продуктовых идей | [Итоговый отчёт, раздел 7](reports/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82.md) и [сводка с баллами](research/codex/E-ideas/E-00-summary.md) |
| Что делать в ближайшие недели | [Итоговый отчёт, раздел 10](reports/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82.md) |
| Проверить конкретную цифру | заметки с источниками в разделе [«Материалы»](#материалы) |

Отчёт лежит в одном файле: сначала полная русская версия, затем полная
[английская](reports/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82.md#english-version).

### Главный вывод

**Полиграфологу нужен ассистент, а не AI-детектор лжи.** Продукт, который сам
выносит вывод о правдивости человека, не выдерживает проверки наукой, правом
и рынком. Продукт, который помогает специалисту документировать работу,
контролировать качество записи и учить, выдерживает.

- **Наука.** Полиграф при проверке по конкретному событию работает заметно
  лучше случайного, но при массовом скрининге с редким нарушением даёт почти
  одни ложные тревоги. Превосходство алгоритмов автоматического обсчёта над
  экспертом в изученных материалах не показано. Методы по видео, голосу и
  тексту вне собственного набора данных работают около случайного уровня.
- **Данные.** Модель, обученная на архиве одного специалиста без независимо
  подтверждённых исходов, учится повторять его заключения, а не распознавать
  ложь.
- **Право.** В ЕС вывод эмоций на рабочем месте запрещён с 02.02.2025; в США
  полиграф закрыт большинству частных работодателей. В Украине профильного
  закона нет, а результат полиграфа — ориентировочная информация, не
  доказательство. Использовать архив для обучения «как есть» нельзя: нужны
  согласия, а материалы проверки по договору могут принадлежать заказчику
  проверки.
- **Рынок.** Потребность подтверждена, платежи — нет. Прямые конкуренты
  ассистента существуют, но ни одной подтверждённой покупки украинского
  AI-помощника не найдено.

Это исследование, а не юридическая консультация. Места, где нужен юрист,
помечены в отчёте.

### Рейтинг идей и очередность пилотов — разные вещи

<img src="assets/ranking-vs-order.ru.svg" alt="Схема: рейтинг самостоятельных идей (H01, H08, H14) и очередность разработки (H01, H08, модуль качества записи); H14 — резервный рынок" width="100%">

**Рейтинг** отвечает на вопрос «какая самостоятельная идея сильнее».
**Очередность** отвечает на вопрос «что строить первым», и в ней есть шаг,
который в рейтинге не стоит на третьем месте.

Рейтинг самостоятельных гипотез в итоговом отчёте (в скобках — балл из 35 в
[исходной рыночной оценке](research/codex/E-ideas/E-00-summary.md)):

| Место | Гипотеза | Балл |
|---|---|---|
| 1 | [H01](research/codex/E-ideas/H01.md) — ассистент полиграфолога: от беседы до подписанного заключения | 25 |
| 2 | [H08](research/codex/E-ideas/H08.md) — тренажёр чтения полиграмм для школ | 25 |
| 3 | [H14](research/codex/E-ideas/H14.md) — ассистент для служебных расследований | 23 |

H01 и H08 набрали поровну, поэтому порядок между ними задаёт не сумма, а
правило выбора при ничьей: выше идея с более прямым доступом к покупателю.
Это решение, а не расчёт. При равных весах критериев впереди H08; H01
выходит вперёд только при тройном весе рынка и двойном весе достижимости.
Разбор чувствительности и всех перестановок — в разделе 7 отчёта.

Очередность разработки:

| Шаг | Что строить | Почему в этом порядке |
|---|---|---|
| 1 | H01 — локальный ассистент на украинской и русской речи | Есть договорное требование к сроку заключения и опубликованная цена аналога |
| 2, параллельно | H08 — тренажёр | Можно начать без единого реального дела; строит ядро для шага 3 |
| 3 | Модуль качества записи и слепого второго чтения ([H03](research/codex/E-ideas/H03.md) в изменённой постановке и [H02](research/codex/E-ideas/H02.md)) | Развитие учебного ядра; здесь архив и квалификация заказчика дают преимущество |

H14 остаётся резервным рынком для ядра H01 и проверяется отдельно, когда
появится расследователь с задачей и бюджетом.

Не рекомендуется начинать: бесконтактный скрининг ([H10](research/codex/E-ideas/H10.md)),
корпоративную платформу проверки персонала ([H06](research/codex/E-ideas/H06.md)), онлайн-тест на
скрываемую информацию ([H11](research/codex/E-ideas/H11.md)), собственный прибор
([H12](research/codex/E-ideas/H12.md)), учётную систему для ведомств ([H07](research/codex/E-ideas/H07.md)).

### План проверки на 2–4 недели

<img src="assets/validation-plan.ru.svg" alt="Схема: план проверки по четырём неделям и критерии продолжения; все данные повторены в таблице ниже" width="100%">

План не выполнялся. Результат за этот срок не гарантирован: один только
прототип ассистента оценивается в 2–6 недель.

| Неделя | Что делается |
|---|---|
| 1 | Ответы заказчика на вопросы о приборе, архиве, исходах и согласиях; пробная выгрузка данных с прибора; восемь интервью с практиками и два с преподавателями; три вопроса юристу |
| 2 | Два прототипа на постановочном материале: ассистент на четырёх беседах, тренажёр на 12 учебных фрагментах |
| 3 | Замеры: время до готового документа в трёх режимах и ошибки, меняющие смысл |
| 4 | Деньги и решение: участники платят сами |

Критерии продолжения заданы заранее:

- **H01:** трое разных плательщиков из восьми участников и медианная экономия
  строго больше 10 минут на документ после вычитки.
- **H08:** экономия времени преподавателя не менее 25% без роста ошибок,
  фактически оплаченное первое занятие и отдельное решение о повторе с
  бюджетом.

Проект останавливается независимо от интереса участников, если обычная
подстановка в шаблон даёт ту же экономию, если вычитка съедает выигрыш или
если единственная рабочая архитектура требует передавать материалы наружу
без разрешения заказчика проверки.

### Материалы

| Тема | Файлы |
|---|---|
| Итоговый отчёт | [Полиграфологу нужен ассистент, а не AI-детектор лжи](reports/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82.md) |
| Наука и точность методов | [первый проход](research_notes/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82/%D0%BD%D0%B0%D1%83%D0%BA%D0%B0_%D0%B8_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D0%BC%D0%B5%D1%82%D0%BE%D0%B4%D0%BE%D0%B2.md), [сверка с первоисточниками](research_notes/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82/%D0%BF%D1%80%D0%BE%D1%85%D0%BE%D0%B42_%D0%BF%D0%B5%D1%80%D0%B2%D0%BE%D0%B8%D1%81%D1%82%D0%BE%D1%87%D0%BD%D0%B8%D0%BA%D0%B8_%D0%B8_%D1%80%D1%83%D1%81_%D1%83%D0%BA%D1%80_%D0%BB%D0%B8%D1%82%D0%B5%D1%80%D0%B0%D1%82%D1%83%D1%80%D0%B0.md), [смежные и новые методы](research_notes/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82/%D0%BF%D1%80%D0%BE%D1%85%D0%BE%D0%B42_%D1%81%D0%BC%D0%B5%D0%B6%D0%BD%D1%8B%D0%B5_%D0%B8_%D0%BD%D0%BE%D0%B2%D1%8B%D0%B5_%D0%BC%D0%B5%D1%82%D0%BE%D0%B4%D1%8B.md) |
| AI/ML в детекции лжи | [алгоритмы, датасеты, модели](research_notes/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82/ai_ml_%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F_%D0%BB%D0%B6%D0%B8.md) |
| Право и этика | [Украина, ЕС, США](research_notes/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82/%D0%BF%D1%80%D0%B0%D0%B2%D0%BE_%D0%B8_%D1%8D%D1%82%D0%B8%D0%BA%D0%B0.md), [Украина: институты и практика](research_notes/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82/%D0%BF%D1%80%D0%BE%D1%85%D0%BE%D0%B42_%D1%83%D0%BA%D1%80%D0%B0%D0%B8%D0%BD%D0%B0_%D0%B8%D0%BD%D1%81%D1%82%D0%B8%D1%82%D1%83%D1%82%D1%8B_%D0%B8_%D0%BF%D1%80%D0%B0%D0%BA%D1%82%D0%B8%D0%BA%D0%B0.md), [права на данные и экспортные рынки](research_notes/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82/%D0%BF%D1%80%D0%BE%D1%85%D0%BE%D0%B42_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5_%D0%B8_%D1%8D%D0%BA%D1%81%D0%BF%D0%BE%D1%80%D1%82%D0%BD%D1%8B%D0%B5_%D1%80%D1%8B%D0%BD%D0%BA%D0%B8.md) |
| Техническая сборка | [приборы, форматы, датчики, валидация](research_notes/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82/%D1%82%D0%B5%D1%85%D0%BD%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%81%D0%B1%D0%BE%D1%80%D0%BA%D0%B0.md) |
| Потребности полиграфологов | [рабочий процесс и боли](research_notes/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82/%D0%BF%D1%80%D0%BE%D1%85%D0%BE%D0%B42_%D1%80%D0%B0%D0%B1%D0%BE%D1%87%D0%B8%D0%B9_%D0%BF%D1%80%D0%BE%D1%86%D0%B5%D1%81%D1%81_%D0%B8_%D0%BF%D0%BE%D1%82%D1%80%D0%B5%D0%B1%D0%BD%D0%BE%D1%81%D1%82%D0%B8_%D0%BF%D0%BE%D0%BB%D0%B8%D0%B3%D1%80%D0%B0%D1%84%D0%BE%D0%BB%D0%BE%D0%B3%D0%BE%D0%B2.md) |
| Продукты и конкуренты | [полиграфы и ПО](research/codex/A1-polygraphs.md), [альтернативные методы](research/codex/A2-alternatives.md), [Украина](research/codex/A3-ukraine.md) |
| Рынок | [размер и сегменты](research/codex/B-market.md), [закупки Prozorro](research/codex/B2-prozorro.md) |
| Бизнес-модели | [договоры, оплаты, экономика выхода на рынок](research/codex/C-business.md) |
| Продуктовые гипотезы | [сводка и рейтинг 14 гипотез](research/codex/E-ideas/E-00-summary.md), [файлы по гипотезам](research/codex/E-ideas/) |

Заметки и разборы гипотез написаны на русском. Заметки второго прохода
(`проход2_*`) исправляют первый проход; при расхождении верен второй.

### Как читать

- У фактов указан источник и дата обращения.
- `UNKNOWN` и `NOT VERIFIED` означают, что данных нет или они не
  подтверждены; `SNIPPET-ONLY` — что источник известен только по поисковой
  выдержке.
- Заявления вендоров отделены от проверенных фактов, оценки отчёта — от того
  и другого.
- Суммы из Prozorro бывают трёх видов: ожидаемая, подписанная и оплаченная.
  В тексте указано, какая именно.

### Кто что делал

Исследование вели два AI-агента. Claude: наука, AI/ML, право, техническая
сборка, итоговый отчёт. OpenAI Codex: продукты, рынок, бизнес-модели, разбор
гипотез, рецензия отчёта. Правила работы: [`AGENTS.md`](AGENTS.md). Связь с
экосистемой ASRP: [`.asrp/project.yaml`](.asrp/project.yaml). История изменений:
[`CHANGELOG.md`](CHANGELOG.md).

---

<a id="english"></a>

[Русский](#lie-detector-research) · **English**

## ENGLISH VERSION

<img src="assets/banner.en.svg" alt="lie-detector-research: a polygraph examiner needs an assistant, not an AI lie detector" width="100%">

Research for a practicing polygraph examiner in Odesa: whether to build an AI
product in deception detection, which one, for which market, and what to
build it from.

**Status as of 27.12.2026:** the research is complete. The final report is
available in Russian and English. The findings have not been tested in
practice: the 2–4 week validation plan is described but has not been carried
out, and the client has not yet answered the key questions.

### Where to start

| If you need | Read |
|---|---|
| The whole conclusion in five minutes | [Final report, section 1 "Summary"](reports/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82.md#english-version) |
| A comparison of 14 product ideas | [Final report, section 7](reports/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82.md#english-version) and the [scored summary](research/codex/E-ideas/E-00-summary.md) (in Russian) |
| What to do in the coming weeks | [Final report, section 10](reports/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82.md#english-version) |
| To check a specific figure | the sourced notes under [Materials](#materials) (in Russian) |

The report is a single file: the full Russian version first, then the full
[English version](reports/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82.md#english-version).

### Main finding

**A polygraph examiner needs an assistant, not an AI lie detector.** A product
that itself issues a verdict on a person's truthfulness does not survive
scrutiny from science, law and the market. A product that helps the examiner
document the work, control recording quality and teach does.

- **Science.** In a test about a specific event the polygraph performs well
  above chance, but in mass screening for a rare violation it produces almost
  nothing but false alarms. The materials reviewed do not show automated
  scoring algorithms outperforming an expert. Methods based on video, voice
  and text perform near chance outside their own dataset.
- **Data.** A model trained on one examiner's archive without independently
  confirmed outcomes learns to repeat that examiner's conclusions, not to
  detect deception.
- **Law.** In the EU, inferring emotions in the workplace has been prohibited
  since 02.02.2025; in the USA the polygraph is closed to most private
  employers. Ukraine has no dedicated law, and a polygraph result is
  indicative information, not evidence. The archive cannot be used for
  training as is: consent is required, and under a contract the examination
  materials may belong to the customer who ordered the examination.
- **Market.** The need is confirmed; payments are not. Direct competitors of
  an assistant exist, but no confirmed purchase of a Ukrainian AI assistant
  was found.

This is research, not legal advice. Points that need a lawyer are marked in
the report.

### The ranking of ideas and the order of pilots are different things

<img src="assets/ranking-vs-order.en.svg" alt="Diagram: ranking of standalone ideas (H01, H08, H14) and order of development (H01, H08, recording quality module); H14 is a reserve market" width="100%">

The **ranking** answers "which standalone idea is stronger". The **order**
answers "what to build first", and it contains a step that is not third in
the ranking.

Ranking of standalone hypotheses in the final report (in brackets, the score
out of 35 in the [original market assessment](research/codex/E-ideas/E-00-summary.md)):

| Place | Hypothesis | Score |
|---|---|---|
| 1 | [H01](research/codex/E-ideas/H01.md) — examiner assistant: from interview to signed conclusion | 25 |
| 2 | [H08](research/codex/E-ideas/H08.md) — chart-reading simulator for schools | 25 |
| 3 | [H14](research/codex/E-ideas/H14.md) — assistant for internal investigations | 23 |

H01 and H08 scored equally, so the order between them is set not by the sum
but by the tie-break rule: the idea with more direct access to the buyer goes
higher. This is a decision, not a calculation. With equal criterion weights
H08 leads; H01 leads only with a triple weight on the market and a double
weight on attainability. The sensitivity analysis and every change of place
are in section 7 of the report.

Order of development:

| Step | What to build | Why in this order |
|---|---|---|
| 1 | H01 — a local assistant for Ukrainian and Russian speech | There is a contractual deadline for the conclusion and a published price of a counterpart |
| 2, in parallel | H08 — the simulator | It can start without a single real case and builds the core for step 3 |
| 3 | A module for recording quality and blind second reading ([H03](research/codex/E-ideas/H03.md) in a changed framing plus [H02](research/codex/E-ideas/H02.md)) | An extension of the training core; here the client's archive and qualification give an advantage |

H14 remains a reserve market for the H01 core and is tested separately, once
an investigator with a task and a budget appears.

Not recommended to start: contactless screening ([H10](research/codex/E-ideas/H10.md)), a
corporate personnel-screening platform ([H06](research/codex/E-ideas/H06.md)), an online concealed
information test ([H11](research/codex/E-ideas/H11.md)), a new instrument ([H12](research/codex/E-ideas/H12.md)), a
record-keeping system for state bodies ([H07](research/codex/E-ideas/H07.md)).

### Validation plan for 2–4 weeks

<img src="assets/validation-plan.en.svg" alt="Diagram: the four-week validation plan and the criteria for continuing; all data is repeated in the table below" width="100%">

The plan has not been carried out. A result within this period is not
guaranteed: the assistant prototype alone is estimated at 2–6 weeks.

| Week | What is done |
|---|---|
| 1 | The client's answers about the instrument, archive, outcomes and consent; a trial data export from the instrument; eight interviews with practitioners and two with instructors; three questions to a lawyer |
| 2 | Two prototypes on staged material: the assistant on four interviews, the simulator on 12 training fragments |
| 3 | Measurements: time to a finished document in three modes, and errors that change the meaning |
| 4 | Money and the decision: the participants are the ones who pay |

The criteria for continuing are set in advance:

- **H01:** three different payers out of eight participants and a median
  saving of strictly more than 10 minutes per document after proofreading.
- **H08:** a saving of instructor time of at least 25% without an increase in
  errors, an actually paid first session, and a separate decision to repeat
  with a budget.

The project stops regardless of the participants' interest if ordinary
template filling gives the same saving, if proofreading cancels the gain, or
if the only workable architecture requires sending materials outside without
the permission of the customer who ordered the examination.

### Materials

| Topic | Files |
|---|---|
| Final report | [A polygraph examiner needs an assistant, not an AI lie detector](reports/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82.md#english-version) |
| Science and accuracy of methods | [first pass](research_notes/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82/%D0%BD%D0%B0%D1%83%D0%BA%D0%B0_%D0%B8_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D0%BC%D0%B5%D1%82%D0%BE%D0%B4%D0%BE%D0%B2.md), [primary-source verification](research_notes/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82/%D0%BF%D1%80%D0%BE%D1%85%D0%BE%D0%B42_%D0%BF%D0%B5%D1%80%D0%B2%D0%BE%D0%B8%D1%81%D1%82%D0%BE%D1%87%D0%BD%D0%B8%D0%BA%D0%B8_%D0%B8_%D1%80%D1%83%D1%81_%D1%83%D0%BA%D1%80_%D0%BB%D0%B8%D1%82%D0%B5%D1%80%D0%B0%D1%82%D1%83%D1%80%D0%B0.md), [adjacent and emerging methods](research_notes/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82/%D0%BF%D1%80%D0%BE%D1%85%D0%BE%D0%B42_%D1%81%D0%BC%D0%B5%D0%B6%D0%BD%D1%8B%D0%B5_%D0%B8_%D0%BD%D0%BE%D0%B2%D1%8B%D0%B5_%D0%BC%D0%B5%D1%82%D0%BE%D0%B4%D1%8B.md) |
| AI/ML in deception detection | [algorithms, datasets, models](research_notes/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82/ai_ml_%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F_%D0%BB%D0%B6%D0%B8.md) |
| Law and ethics | [Ukraine, EU, USA](research_notes/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82/%D0%BF%D1%80%D0%B0%D0%B2%D0%BE_%D0%B8_%D1%8D%D1%82%D0%B8%D0%BA%D0%B0.md), [Ukraine: institutions and practice](research_notes/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82/%D0%BF%D1%80%D0%BE%D1%85%D0%BE%D0%B42_%D1%83%D0%BA%D1%80%D0%B0%D0%B8%D0%BD%D0%B0_%D0%B8%D0%BD%D1%81%D1%82%D0%B8%D1%82%D1%83%D1%82%D1%8B_%D0%B8_%D0%BF%D1%80%D0%B0%D0%BA%D1%82%D0%B8%D0%BA%D0%B0.md), [data rights and export markets](research_notes/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82/%D0%BF%D1%80%D0%BE%D1%85%D0%BE%D0%B42_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5_%D0%B8_%D1%8D%D0%BA%D1%81%D0%BF%D0%BE%D1%80%D1%82%D0%BD%D1%8B%D0%B5_%D1%80%D1%8B%D0%BD%D0%BA%D0%B8.md) |
| Technical build | [instruments, formats, sensors, validation](research_notes/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82/%D1%82%D0%B5%D1%85%D0%BD%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%81%D0%B1%D0%BE%D1%80%D0%BA%D0%B0.md) |
| Examiners' needs | [workflow and pain points](research_notes/AI%20%D0%B4%D0%B5%D1%82%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BB%D0%B6%D0%B8%20%D1%80%D1%8B%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82/%D0%BF%D1%80%D0%BE%D1%85%D0%BE%D0%B42_%D1%80%D0%B0%D0%B1%D0%BE%D1%87%D0%B8%D0%B9_%D0%BF%D1%80%D0%BE%D1%86%D0%B5%D1%81%D1%81_%D0%B8_%D0%BF%D0%BE%D1%82%D1%80%D0%B5%D0%B1%D0%BD%D0%BE%D1%81%D1%82%D0%B8_%D0%BF%D0%BE%D0%BB%D0%B8%D0%B3%D1%80%D0%B0%D1%84%D0%BE%D0%BB%D0%BE%D0%B3%D0%BE%D0%B2.md) |
| Products and competitors | [polygraphs and software](research/codex/A1-polygraphs.md), [alternative methods](research/codex/A2-alternatives.md), [Ukraine](research/codex/A3-ukraine.md) |
| Market | [size and segments](research/codex/B-market.md), [Prozorro procurement](research/codex/B2-prozorro.md) |
| Business models | [contracts, payments, go-to-market economics](research/codex/C-business.md) |
| Product hypotheses | [summary and ranking of 14 hypotheses](research/codex/E-ideas/E-00-summary.md), [one file per hypothesis](research/codex/E-ideas/) |

The notes and hypothesis files are in Russian; only the final report and this
page are translated. Second-pass notes (`проход2_*`) correct the first pass;
where they differ, the second pass is right.

### How to read it

- Facts carry their source and retrieval date.
- `UNKNOWN` and `NOT VERIFIED` mean the data is missing or unconfirmed;
  `SNIPPET-ONLY` means the source is known only from a search excerpt.
- Vendor claims are separated from verified facts, and the report's own
  estimates from both.
- Prozorro amounts come in three kinds: expected, signed and paid. The text
  says which one each figure is.

### Who did what

The research was carried out by two AI agents. Claude: science, AI/ML, law,
technical build, the final report. OpenAI Codex: products, market, business
models, the hypothesis files, review of the report. Working rules:
[`AGENTS.md`](AGENTS.md). Link to the ASRP ecosystem:
[`.asrp/project.yaml`](.asrp/project.yaml). Change history:
[`CHANGELOG.md`](CHANGELOG.md).
