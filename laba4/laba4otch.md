# Лабораторная работа 4. 
## Тема: «Основы работы с системой контроля версий Git и веб-сервисом GitHub»

### Выполнил: студент ОмГТУ группы УТС-251т Дуров А.Д. 
### Проверил: доц. к. т. н. Д.В. Ситников

**Цель работы:** Изучить базовые концепции контроля версий, приобрести практические навыки
установки и настройки Git, создания локальных и удаленных репозиториев, а также организации
структуры для хранения последующих лабораторных работ по программированию.

**ход работы:**
1) на компьютер установлен git и произведена проверка версии:

`C:\Users\student>git --version`

`git version 2.56.0.windows.2`


2) произведена глобальная настройка git: добавлены имя и email:

`C:\Users\student>git config --global user.name "AndreiDurovUTS251t"`

`C:\Users\student>git config --global user.email "durowskii@gmail.com"`


3) создана структура локального репозитория: создана корневая папка, в ней инициализирован git-репозиторий

`C:\Users\student>mkdir labsDurov`

`C:\Users\student>cd labsdurov`

`C:\Users\student\labsDurov>git init`

`Initialized empty Git repository in C:/Users/student/labsDurov/.git/`

4) в корневой папке создана директория для первой лабораторной работы,
в неё добавлен файл первой лабораторной работы, проверен статус для проверки добавления файла

`C:\Users\student\labsDurov>mkdir laba1`

`C:\Users\student\labsDurov>git status`
`On branch master`

`No commits yet`

`Untracked files:`
  `(use "git add <file>..." to include in what will be committed)`
        `laba1/`

`nothing added to commit but untracked files present (use "git add" to track)`
`C:\Users\student\labsDurov>git add .`
`C:\Users\student\labsDurov>git status`
`On branch master`

`No commits yet`

`Changes to be committed:`
  `(use "git rm --cached <file>..." to unstage)`
        `new file:   "laba1/\320\224\321\203\321\200\320\276\320\262_\320\243\320\242\320\241251\321\202_\320\233\320\260\320\261\320\260-1_\320\222\320\260\321\200-12.py"`

5) произведён коммит первой лабораторной работы laba1 (коммит - описание изменений)
`C:\Users\student\labsDurov>git commit -m "Initial commit: create structure and laba1"`
`[master (root-commit) 2ccc97e] Initial commit: create structure and laba1`
 `1 file changed, 16 insertions(+)`
 `create mode 100644 "laba1/\320\224\321\203\321\200\320\276\320\262_\320\243\320\242\320\241251\321\202_\320\233\320\260\320\261\320\260-1_\320\222\320\260\321\200-12.py"`

6) локальный git-репозиторий связан с удалённым, на него была успешно добавлена первая лабораторная работа laba1 (произведён пуш)
`C:\Users\student\labsDurov>git remote add origin https://github.com/AndreiDurov/labsDurov.git`
`C:\Users\student\labsDurov>git branch -M main`
`C:\Users\student\labsDurov>git push -u origin main`
`info: please complete authentication in your browser...`
`Enumerating objects: 4, done.`
`Counting objects: 100% (4/4), done.`
`Delta compression using up to 4 threads`
`Compressing objects: 100% (3/3), done.`
`Writing objects: 100% (4/4), 601 bytes | 601.00 KiB/s, done.`
`Total 4 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)`
`To https://github.com/AndreiDurov/labsDurov.git`
 `* [new branch]      main -> main`
`branch 'main' set up to track 'origin/main'.`
7) аналогично создана новая директория и в неё добавлена вторая лабораторная работа laba2
`C:\Users\student\labsDurov>mkdir laba2`

`C:\Users\student\labsDurov>git status`
`On branch main`
`Your branch is up to date with 'origin/main'.`

`nothing to commit, working tree clean`

`C:\Users\student\labsDurov>git add .`
`C:\Users\student\labsDurov>git status`
`On branch main`
`Your branch is up to date with 'origin/main'.`

`Untracked files:`
  `(use "git add <file>..." to include in what will be committed)`
        `laba2/`

`nothing added to commit but untracked files present (use "git add" to track)`

`C:\Users\student\labsDurov>git commit -m "Initial commit: create laba2"`
`[main 4dae2ba] Initial comm`
`C:\Users\student\labsDurov>ons(+)`
`C:\Users\student\labsDurov>\320\224\321\203\321\200\320\276\320\262_\320\243\320\242\320\241251\321\202_\320\233\320\260\320\261\320\260-2_\320\222\320\260\321\200-12.py"`

`C:\Users\student\labsDurov>git remote add origin https://github.com/AndreiDurov/labsDurov.git`
`error: remote origin already exists.`

`C:\Users\student\labsDurov>git branch -M main`

`C:\Users\student\labsDurov>git push -u origin main`
`Enumerating objects: 5, done.`
`Counting objects: 100% (5/5), done.`
`Delta compression using up to 4 threads`
`Compressing objects: 100% (4/4), done.`
`Writing objects: 100% (4/4), 828 bytes | 828.00 KiB/s, done.`
`Total 4 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)`
`To https://github.com/AndreiDurov/labsDurov.git`
   `2ccc97e..4dae2ba  main -> main`
`branch 'main' set up to track 'origin/main'.`

8) аналогично создана новая директория и в неё добавлена третья лабораторная работа laba3
`C:\Users\student\labsDurov>mkdir laba3`

`C:\Users\student\labsDurov>git status`
`On branch main`
`Your branch is up to date with 'origin/main'.`

`Untracked files:`
  `(use "git add <file>..." to include in what will be committed)`
        `laba3/`

`nothing added to commit but untracked files present (use "git add" to track)`
`C:\Users\student\labsDurov>git add .`

`C:\Users\student\labsDurov>git commit -m "Create laba3"`
`[main 6eb2da2] Create laba3`
 `2 files changed, 50 insertions(+)`
 `create mode 100644 laba3/Lab3main.py`
 `create mode 100644 laba3/Lab3module.py`

`C:\Users\student\labsDurov>git status`
`On branch main`
`Your branch is ahead of 'origin/main' by 1 commit.`
  `(use "git push" to publish your local commits)`

`nothing to commit, working tree clean`

`C:\Users\student\labsDurov>git branch -M main`

`C:\Users\student\labsDurov>git push -u origin main`
`Enumerating objects: 6, done.`
`Counting objects: 100% (6/6), done.`
`Delta compression using up to 4 threads`
`Compressing objects: 100% (5/5), done.`
`Writing objects: 100% (5/5), 1.32 KiB | 1.32 MiB/s, done.`
`Total 5 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)`
`To https://github.com/AndreiDurov/labsDurov.git`
   `4dae2ba..6eb2da2  main -> main`
`branch 'main' set up to track 'origin/main'.`

##Вывод
В ходе выполнения лабораторной работы я изучил базовые концепции контроля версий,
а также приобрёл навык добавления лабораторных работ в git-репозиторий