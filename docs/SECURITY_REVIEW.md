# Christmas Window – Pre-push security review

Scope: original ChristmasWindow.bundle, SHA-256 `d432a65f94c9f66ca06807e76be2b0374313220b769cf8998365f2c77a3cfc0f`. HEAD `8e46465eefec0429e2ffc323230874b0d42fc0a1`. Fresh local clone; git fsck --full completed without errors. 329 commits, 328 tags, 509 unique reachable blobs (101,203,552 bytes), all decoded as UTF-8.

## Results

| Rule | Matches per unique blob occurrence |
|---|---:|
| AWS access ID | 0 |
| AWS secret assignment | 0 |
| GitHub token | 0 |
| Private key | 0 |
| Other token | 0 |
| Credential assignment | 0 |
| Email | 0 |
| Local path | 5020 |
| GitHub username | 1 |
| URL credentials | 0 |
| IP private | 0 |

The username match is the intended repository URL in IMPORT_GUIDE.md. Local paths are development/test paths, mostly TypeScript diagnostics. No Windows user directory matched. Commit author and committer: Historical reconstruction <history-reconstruction@users.noreply.github.com>. No previous seven AWS candidates reproduced.

## Rules (Python regular expressions)

### AWS access ID

```text
(?<![A-Z0-9])(?:AKIA|ASIA|AIDA|AROA|AIPA|ANPA|ANVA|ASCA)[A-Z0-9]{16}(?![A-Z0-9])
```

### AWS secret assignment

```text
(?i)aws.{0,20}secret.{0,15}[:=]\s*[\"\'][A-Za-z0-9/+=]{40}[\"\']
```

### GitHub token

```text
\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})
```

### Private key

```text
-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----
```

### Other token

```text
\b(?:sk-(?:proj-)?[A-Za-z0-9_-]{20,}|xox[baprs]-[A-Za-z0-9-]{10,}|AIza[A-Za-z0-9_-]{35}|sk_live_[A-Za-z0-9]{16,})
```

### Credential assignment

```text
(?i)\b(?:password|passwd|api[_-]?key|access[_-]?token|client[_-]?secret|secret[_-]?key)\s*[\"\']?\s*[:=]\s*[\"\'][^\"\'\r\n]{6,200}[\"\']
```

### Email

```text
(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b
```

### Local path

```text
(?i)(?:[A-Z]:[\\/](?:Users|GitHub|Documents)[\\/]|/(?:home|Users|mnt/data|tmp)/)[^\s\"\'<>]{0,150}
```

### GitHub username

```text
(?i)MarcAndreWyss
```

### URL credentials

```text
https?://[^\s/@:]+:[^\s/@]+@[^\s/]+
```

### IP private

```text
\b(?:192\.168\.\d{1,3}\.\d{1,3}|10\.\d{1,3}\.\d{1,3}\.\d{1,3})\b
```

## Limitations

Pattern-based review only; no Gitleaks executable available, no credential validity checks, no decoding of embedded encoded payloads, no exhaustive manual privacy review, no comprehensive scanning of arbitrary secret formats or commit message contents. Private IP rule covers only 10/8 and 192.168/16. CSV lists each matching occurrence and its reachable commit/path locations; untagged commits have blank tag fields. Historical evidence paths are not necessarily the original version tag. No repository content or bundle changed.

## Independent local scan (2026-12-07)

User-provided PowerShell screenshot: Gitleaks 8.30.1, `gitleaks git --log-opts="--all" --verbose --redact=100 .`, 329 commits scanned, approximately 15,459,780 bytes, 2.17 seconds, no leaks found, exit code 0. The scan covered the original imported history, not subsequent changes. No exhaustive manual privacy review is claimed.
