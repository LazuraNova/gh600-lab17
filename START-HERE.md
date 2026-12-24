# GH-600 | Практикум LAB-17

Начни с первого раздела. Время на первую попытку — 15 минут. В этой версии собраны исходная задача Oracle, восемь учебных историй, новый скрипт проверки, профиль агента и один ручной workflow. Все данные вымышлены. Материалы Udemy в репозиторий не входят.

## 1. Как отличить старый зелёный отчёт от актуального

Распакуй папку. Открой её в VS Code и открой терминал в корне, где лежит `issue.md`. Для этого раздела достаточно Python 3.9+. Если дома Windows, замени `python3` на `py`. На Mac при отсутствии Python используй [установщик Python](https://www.python.org/downloads/macos/).

1. Прочитай `issue.md`. Сравни `reports/R03.json` и `reports/R05.json`. Оба отчёта зелёные. Какой можно передать на ревью? Запиши два поля, которые меняют решение.
2. Сравни `R02` и `R06`. Разрешён один повтор **на всю операцию**. Когда стоит передать проблему инженеру среды?
3. Предскажи по каждому отчёту решение и только затем запусти команды по очереди.

```sh
python3 practice/replay.py R03
python3 practice/replay.py R05
python3 practice/replay.py R02
python3 practice/replay.py R06
```

Скрипт завершится с кодом 1 во всех случаях, кроме R05. Это намеренная блокировка следующего шага. Прочитай `action` и `evidence`. Ограничение повторов моделируется полем отчёта, скрипт не пытается подключаться к БД. Проверка не запускает SQL. `workflow_sha` относится к репозиторию практикума, `tested_revision` и `current_revision` относятся к вымышленной истории внутри него.

Дополнительно проверь R04 и R07. Сформулируй, как один и тот же статус PASS скрывает разные причины остановки. Полный ключ лежит в `coach/key.md`. Вторая задача на сравнение ответов модели описана в `README.md`.

## 2. Домашний Mac и пустой аккаунт

Один компьютер для всех заданий. Установи [VS Code](https://code.visualstudio.com/) и открой папку через File → Open Folder. Войди в личный аккаунт GitHub. Все команды ниже предназначены для домашнего Mac. При наличии [Homebrew](https://brew.sh/) поставь только недостающие инструменты.

```sh
git --version
python3 --version
brew install gh uv
brew install --cask copilot-cli
gh auth login --web --git-protocol https
gh auth status
copilot login
copilot --version
```

Если Git предлагает установить Command Line Tools, дай установке завершиться. Отдельная авторизация Copilot CLI позволяет проверить, какой личный аккаунт используется. При ограничении Copilot Free задания 1 и 3 доступны без запросов к модели. [Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli) · [GitHub CLI](https://cli.github.com/manual/gh_auth_login)

### Первая отправка в GitHub

Команды выполняй в новой распакованной папке. Проверь `pwd` и отсутствие родительского Git-репозитория. Сначала выполни команды до просмотра подготовленных файлов включительно. У Git должны быть заданы личные user.name и user.email. При необходимости используй адрес noreply из GitHub Settings → Emails.

```sh
git init -b main
git add .github .gitignore README.md START-HERE.md answer-template.json baseline coach issue.md labs.md practice reports review-task.md run.sql src tests
git diff --cached --stat
```

Убедись, что в списке только учебные файлы, включая скрытую папку `.github`. Следующие команды создадут **приватный** репозиторий и отправят в него коммит. Если такое имя уже занято, выбери новое.

```sh
git commit -m "Add the synthetic LAB-17 exercise"
gh repo create gh600-lab17 --private --source=. --remote=origin --push
```

[Создание репозитория](https://cli.github.com/manual/gh_repo_create) · [Запуск вручную](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow)

## 3. Ручной workflow и свидетельства проверки

В GitHub открой Actions → LAB-17 evidence → Run workflow. При отсутствии кнопки проверь, что файл `.github/workflows/rehearse.yml` попал в основную ветку, Actions разрешены, а у аккаунта есть право записи и доступные минуты. Запуски расходуют минуты Actions. При ограничениях выполни раздел 1 и разбери YAML локально.

| plan | report | Что предсказать до запуска |
|---|---|---|
| reject | R05 | Упадёт validate_plan. Обе следующие стадии пропустятся. |
| accept | R03 | Recorder сохранит оригинал, Reviewer сохранит решение и завершится ошибкой. Ревью не начнётся. |
| accept | R05 | Обе задачи пройдут. Последний шаг объявит готовность к человеческой проверке. |

После каждого запуска посмотри на граф, Summary и Artifacts. Для второго и третьего запусков найди два отдельных артефакта. Названия содержат роль, отчёт, run ID и номер попытки. Срок хранения в примере — семь дней. Загляни в `out` внутри шага и в файлы архива. Ссылки пишутся в сводку job, не в PR. У workflow нет прав записи в репозиторий. `fail-fast: false` даёт второй задаче закончить сбор сведений при сбое первой.

**Проверка свежести.** Сохрани SHA зелёного запуска A. В учебной ветке добавь через GitHub безобидный комментарий к README, получив коммит B. Выбери Re-run all jobs у A, затем создай новый запуск с теми же вводными на ветке B. Сравни `workflow_sha`, `workflow_run` и `workflow_attempt`. Повтор A использует исходный SHA. У нового запуска другой run ID. Для события pull_request дополнительно уточняй, проверялся ли head или тестовый merge-коммит.

Это модель управления потоком. Поле plan задаёт сам инициатор. Для настоящего независимого одобрения нужен защищённый механизм с проверкой личности. Две роли выполняют скрипты без LLM. Здесь нет деплоя, автоматического merge или проверки PL/SQL. [Зависимости jobs](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idneeds) · [Повтор запуска](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs) · [Артефакты](https://github.com/actions/upload-artifact)

## 4. Copilot CLI и GitHub MCP

Осмотри профиль `.github/agents/lab-reviewer.agent.md`. В запущенном из этой папки `copilot` проверь доступность через `/agent`, затем выйди и попробуй одну программную команду. Если разрешение на чтение запрошено или запуск ограничен, используй интерактивный режим и разрешай только чтение учебных файлов. Не выдавай полный доступ для устранения ошибки.

```sh
copilot --agent=lab-reviewer -p "Read issue.md, tests/cases.csv and reports/R03.json. Is the outcome reusable? Cite both revisions."
```

Сравни с `-i`. Что должно завершиться самостоятельно в CI? Для эксперимента с памятью задай в интерактивной сессии ограничение «только анализ R03», выполни `/compact`. Сравни `/context` и `/session checkpoints`, затем прочитай сводку по номеру, если она создана. Поддержку команд своей версии проверь через `/help`. Перенеси в новую сессию только цель, версию, проверенные шаги, оставшуюся работу и границы.

**MCP только дома.** Заведи в личном учебном репозитории issue с текстом из `issue.md`. Подключи [официальный удалённый сервер GitHub для VS Code](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/customize-copilot/extend-copilot-with-tools-and-context/set-up-the-github-mcp-server). В списке инструментов чата оставь только нужное чтение issue, отключи shell и редактирование. Проверь выданные права и журнал вызова. Назови отдельно, кто публикует каталог, какая политика разрешает сервер, как выбираются tools и какие права у учётных данных. Проверка политик организации на личном аккаунте остаётся теоретической.

**Если есть Copilot Pro.** В отдельном учебном задании попроси Copilot в облаке предложить исправление только в `src/route.pkb`, открыть PR и указать, какие тесты реально запускались. Не выдавай секреты. Проверь ветку, репозиторий, инструкции, журнал подготовки среды и фактический diff. В режиме Free смоделируй такой же PR локально в ветке. [Параметры CLI](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference) · [Среда GitHub Actions для Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/customize-the-agent-environment)

## 5. Изоляция, план и откат

Из корня с первым коммитом создай две одноразовые рабочие копии.

```sh
git worktree add -b lab/code ../lab17-code main
git worktree add -b lab/docs ../lab17-docs main
git worktree list
```

В первой копии предложи изменение пакета, во второй подготовь независимую памятку по процедуре ревью за рамками патча LAB-17. Выполни `git add src/route.pkb` только в первой. Сравни `git status --short` и `git diff --cached` в обеих. Объясни, кто будет владельцем файла, если обе роли захотят менять один пакет. Проверку итогового патча запускай после его появления. В ветке памятки создай и закоммить пробную строку в новом файле. Проверь `git log -1 --oneline` и на чистой рабочей копии отмени только этот учебный коммит через `git revert --no-edit HEAD`. Сравни историю и изменения.

**Spec Kit по желанию.** Удобно начать в отдельной новой папке рядом с практикумом. При доступном uv и Python 3.11+ выполни из корня практикума эти команды.

```sh
uv tool install specify-cli
specify version
cd ..
specify init lab17-spec --integration copilot --script sh
```

Открой lab17-spec и скопируй туда только учебные `issue.md` и `tests/cases.csv` с сохранением пути. В текущем режиме навыков вызывай в чате по одному `/speckit-constitution`, `/speckit-specify`, `/speckit-plan`, `/speckit-tasks`. Сверяй названия с установленной версией. Отдельно укажи, что создавать документы плана можно здесь, а патч в целевом проекте ограничен `src/route.pkb`. Перед реализацией остановись для проверки. Как ловить ошибку, если агент изменил и условие в коде, и ожидаемый результат? [Spec Kit](https://github.github.io/spec-kit/quickstart.html) · [Git worktree](https://git-scm.com/docs/git-worktree) · [Git revert](https://git-scm.com/docs/git-revert)

В `labs.md` собраны задания по шести разделам. Настоящий SQL-прогон описан в `README.md` как дополнительная практика на отдельной учебной БД. До экзамена можно ограничиться воспроизведением отчётов. Используй только вымышленные данные. Рабочие репозитории, токены и материалы теста оставь за пределами личного GitHub.
