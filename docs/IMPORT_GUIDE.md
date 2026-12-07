# Christmas Window – Import guide

This guide describes the original migration into an empty repository, not routine development. For the existing repository, use `git clone https://github.com/MarcAndreWyss/ChristmasWindow.git`.

## Prerequisites

Install Git for Windows from https://git-scm.com/download/win if needed. Create an empty private repository at https://github.com/MarcAndreWyss/ChristmasWindow (no README, license or initial commit). Keep the bundle, PowerShell script and checksum file together. Do not publish until you have reviewed historical source and evidence for personal data or secrets.

## Local import (recommended first)

Open PowerShell in the extracted migration folder:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\Import-ChristmasWindow.ps1
```

This creates a local ChristmasWindow folder, verifies the checksum and Git objects, and configures the remote. It does not upload anything. The execution-policy override applies only to this process. Inspect the files and history first.

## Upload after review

```powershell
cd ChristmasWindow
git ls-remote origin
```

The command must succeed and return no refs. If it fails or prints refs, stop. Authenticate using Git Credential Manager if prompted. Confirm the repository is private in GitHub settings. Then:

```powershell
git push --atomic -u origin main --tags
```

No force push is needed. The script also supports `-Push` for a fresh local destination, with explicit confirmation. If GitHub rejects an atomic push, investigate the error rather than force pushing.

## Verify

```powershell
git rev-list --count HEAD
git tag --list | Measure-Object
git status
git log --oneline -10
```

Expected at initial import: 329 commits and 328 tags. Later commits increase the count. The default branch is main. No GitHub Releases are created automatically. The application remains V1.48.14.14; migration documentation is unreleased. At initial import, CI was proposed and had not run on GitHub. Subsequent workflow runs are recorded in GitHub Actions. Review Actions results before declaring a stable release.

## Browse historical versions

```powershell
git show v1.48.14.5:christmas-window.html
git diff v1.48.14.5 v1.48.14.14 -- christmas-window.html
git switch --detach animation-lab-v1.26
git switch main
```

Historical commits use reconstruction timestamps and a neutral reconstruction identity, not invented original authorship. Git tags identify archived snapshots; they do not imply a published release.
