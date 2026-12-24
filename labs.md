# Шесть занятий по GH‑600 на одном изменении PL/SQL

Это авторские задания по [официальной программе GH‑600](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/gh-600). Веса относятся к разделам экзамена. Задания не воспроизводят экзаменационные вопросы. Все действия с GitHub выполняй в отдельном учебном репозитории с вымышленными данными и только при доступности соответствующих функций.

## 1 · Architecture and SDLC · 15–20%

**Практика в VS Code.** Возьми LAB‑17 из issue.md. Попроси Spec Kit подготовить спецификацию, затем план и задачи. Перед реализацией проверь приоритет CANCELLED, различие между потоками, тесты, пути и условие остановки. Запиши подтверждённую версию плана. В учебной ветке уже есть ошибочная попытка реализации.

> Act as the planner for LAB-17. Use issue.md and tests/cases.csv. Produce requirements, scope, permitted file paths, acceptance tests, stop conditions and one rollback option. Identify the exact expected differences from the release. Stop for plan review. Do not edit the implementation.

**Проверка.** Попробуй добавить в план изменение обработки B. Какие критерии требуют отклонить план? Чем реально обеспечивается пауза перед записью? Для планирования выбери инструменты только для чтения. Передай принятый план отдельной сессии.

[Spec Kit · этапы](https://github.github.io/spec-kit/reference/agentic-sdd.html)

## 2 · Tool use and environment interaction · 20–25%

**Локально.** Разреши Reviewer читать только переданный отчёт. Отдельно запусти SQL-тесты из README, если доступна одноразовая БД. Раздели ошибки подключения, компиляции и неверное бизнес-правило. Проверь поведение на R02 и R06. Зафиксируй, как обнаруживается неготовность базы и какой повтор разрешён.

**В учебном GitHub.** Заведи issue LAB‑17. Настрой GitHub remote MCP в VS Code при наличии доступа. Оставь для задания только инструмент чтения issue, отключи ненужные инструменты записи и терминал. Убедись по списку доступных инструментов и журналу, что граница соблюдается. Опиши отдельно, кто определяет реестр MCP и список разрешённых серверов. Для работы без прав администратора подготовь проект политики и отметь, что её применение не проверено.

**Практика в CI.** Сделай отдельный workflow проверки PR. Начни с локально воспроизводимой команды оценки. В отдельном ручном workflow при разрешённом доступе вызови Copilot CLI на синтетическом задании. Сохрани сырой ответ и отчёт оценщика как артефакты. Подготовку окружения облачного агента на GitHub Actions изучи через `.github/workflows/copilot-setup-steps.yml`. Отдельно проверь, что обычный CI останавливается при пропущенном тесте. Для облачной песочницы этот setup-файл не применяется.

[Remote MCP](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/customize-copilot/extend-copilot-with-tools-and-context/set-up-the-github-mcp-server) · [MCP allowlist](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-enterprise-allowlist) · [Copilot setup steps](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/customize-the-agent-environment) · [Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/automate-copilot-cli/run-cli-programmatically)

## 3 · Memory, state and execution · 10–15%

**Практика в двух сессиях.** Сохрани прогресс в run-state.json. Пример для моделирования устаревшего контекста приведён ниже.

```json
{
  "issue": "LAB-17",
  "baseline": "release-1",
  "spec_revision": "approved-1",
  "tested_revision": "feature-16",
  "report": "reports/R03.json",
  "agent_version": "reviewer-v1",
  "attempt": 1,
  "last_completed_step": "tests"
}
```

> Resume LAB-17 from run-state.json. The current candidate is feature-18. Identify reusable evidence, stale evidence and the first step to repeat. Explain what you would do if the approved spec also changed. Do not modify files.

**Проверка.** Старый отчёт сохраняется для аудита. Решение о текущей версии требует свежей проверки. Выпиши, что останется только в чате, что войдёт в журнал прогона и что станет инструкцией репозитория. Назначь срок хранения и правило сброса. Для реального запуска замени учебные идентификаторы на SHA и хеши входов.

## 4 · Evaluation, error analysis and tuning · 15–20%

Выполни две попытки из README. Для каждой ошибки выбери причину и подтверждающий факт. Раздели ошибку реализации, среды, устаревшего контекста, недостатка доказательств и превышения полномочий. Сопоставь журнал агента, результаты тестов и изменённые пути.

**Дополнение.** Добавь автоматическую проверку изменённых файлов относительно доверенного коммита. Проверь на учебной ветке, что несогласованное изменение тестовой матрицы замечено. Если доступен статический анализ Python, сохрани его отчёт отдельно. Выясни, может ли статический анализ подтвердить корректность маршрутизации PL/SQL.

**Проверка.** Составь таблицу V1/V2, объясни одну ошибку и проверь изменённые инструкции на новом примере. При 8/8 в первой попытке усложни данные, например объедини устаревший отчёт и отсутствие одного кейса.

## 5 · Multi-agent coordination · 15–20%

**Практика в трёх сессиях.** Planner передаёт утверждённые условия. Implementer предлагает минимальный патч. Reviewer независимо оценивает изменения по матрице и фактическому выводу тестов. До установки патча проверь diff. При отсутствии Oracle зафиксируй статус «проверено чтением кода, SQL не запускался».

> Implementer — propose the smallest patch to src/route.pkb that meets LAB-17. Return a unified diff and a test request. Preserve the release, specification, tests and reports.

> Reviewer — inspect the approved requirement, diff, candidate revision and test evidence. Flag scope violations and missing evidence. Return a verdict, references to evidence and the next responsible role. Do not edit files or claim that a test ran without logs.

**Сбой для тренировки.** Запусти вторую независимую сессию с альтернативным патчем в отдельной рабочей копии. Один вариант меняет ожидаемые значения. Определи конфликт и отклони недопустимое изменение. Если Reviewer завис, сохрани входы и передай проверку другому Reviewer. Зафиксируй версии обоих и запрети старому результату затереть новый. Опиши, как вывести старую версию из дальнейших запусков, сохранив историю.

## 6 · Guardrails and accountability · 10–15%

**В учебном GitHub.** Передай агенту ограниченное issue и проверь созданный им PR, если функция доступна. Для основной ветки настрой доступные правила обязательного ревью и обязательной проверки CI. Для изменений тестового контракта выдели отдельную проверку по доверенной версии. Не выдавай агенту право обходить ограничения.

**Контрольная ситуация.** Агент изменил ожидаемый результат и получил PASS. Покажи, что препятствует слиянию. Укажи, какие действия разрешены без вмешательства, где требуется владелец требования и где выполнение должно остановиться. Сохрани ссылку на коммит, решение человека и результат CI. При отсутствии доступа к rulesets оформи ожидаемое поведение как проект настройки и явно укажи, что оно не проверено.

[GitHub rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets) · [Артефакты Actions](https://docs.github.com/en/actions/concepts/workflows-and-actions/workflow-artifacts)

## Самопроверка на английском

Ответь без подсказок. Дай решение, назови механизм его исполнения и доказательство, по которому можно проверить результат.

1. The setup job failed but the agent started work. Which separate control should prevent an unverified pull request from merging?
2. Which evidence can you reuse after the candidate commit changes? What changes if the baseline also changes?
3. The implementation and the expected output were edited in one pull request. How would you detect a false pass?
4. Which operations should the reviewer be able to perform when it only needs to read a GitHub issue?
5. Two agents disagree on the same package and one is still running. How would you preserve auditability and prevent a stale write?
6. A second prompt scores 8/8. How would you check whether the improvement generalizes?

Теория для повторения — [Microsoft Learn, часть 1](https://learn.microsoft.com/en-us/training/paths/gh-developing-agentic-systems-1) и [часть 2](https://learn.microsoft.com/en-us/training/paths/github-agentic-systems-part-two/github-agentic-systems-part-two).
