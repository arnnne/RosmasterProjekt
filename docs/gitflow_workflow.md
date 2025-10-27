# Gitflow Workflow
>
> Git 4 dummies

``` bash
git config remote.origin.prune true # Löscht autom. alte / gelöschte Zweige aus git branch -a

git remote prune origin --dry-run # demonstriert welche Zweige gelöscht werden würden ohne dies eigentlich zu tun

git remote prune origin # Löscht man. alte / gelöschte Zweige aus git branch -a

git checkout -b my/new/branch remotes/origin/my/new/origin # Wechselt vom jetzigem Branch zu einem anderen Branch

git fetch -a # Holt die neusten Zweige

git branch -a # Listet alle Zweige auf
```
