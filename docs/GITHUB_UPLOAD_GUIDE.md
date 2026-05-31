# Как загрузить проект на GitHub

## 1. Создать репозиторий на GitHub

1. Открыть GitHub.
2. Нажать `New repository`.
3. Название, например: `medcard-online`.
4. Не добавлять README, `.gitignore` и license, потому что они уже есть в проекте.
5. Нажать `Create repository`.

## 2. Выполнить команды в папке проекта

```powershell
cd C:\Users\CLAY\Documents\Codex\2026-05-25\files-mentioned-by-the-user-3
git status
git config user.name "Савошинская М.Н."
git config user.email "ТВОЙ_EMAIL_ОТ_GITHUB"
git add .
git commit -m "Initial MedCard Online project"
git branch -M main
git remote add origin https://github.com/ТВОЙ_ЛОГИН/medcard-online.git
git push -u origin main
```

Если GitHub попросит пароль, нужно использовать не пароль от аккаунта, а Personal Access Token.

## 3. Проверить результат

После `push` открыть страницу репозитория на GitHub. В нем должны быть видны:

- `index.html`, `styles.css`, `app.js`;
- папка `backend`;
- папка `docs`;
- отчеты в `docs/reports`;
- Qase-like отчет в `docs/qase-report`;
- `.gitignore`.

## 4. Если нужен Pull Request

Если работа должна быть отправлена в учебный репозиторий через fork:

1. Сделать fork учебного репозитория.
2. Загрузить изменения в свой fork.
3. Открыть вкладку `Pull requests`.
4. Нажать `New pull request`.
5. В заголовке указать: `Савошинская М.Н. 250541 ЛР1`.

