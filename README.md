# ONEKIT Free

AI가 작업 전에 짧은 실험 결과를 확인할 수 있도록 돕는 한국어 스킬입니다. Codex와 Claude Code용으로 구성했습니다. 별도 앱이나 ONEKIT 계정이 필요하지 않습니다.

[소개 및 설치 안내](https://makisten.github.io/onekit/) · [ZIP 내려받기](https://github.com/makisten/onekit/archive/refs/heads/main.zip) · [공개 문의](https://github.com/makisten/onekit/issues)

## 일반 채팅에서 연결

[AI별 연결 방법](https://makisten.github.io/onekit/#install)에서 ChatGPT, Claude, Gemini 또는 다른 도구를 선택하세요. 이 저장소의 전체 ZIP은 개발 도구용입니다.

- ChatGPT는 웹의 플러그인 ZIP 추가 메뉴가 열려 있고 MCP 연결이 허용된 계정에서 [채팅용 플러그인](https://dzikhqbqrrkqssfftsqs.supabase.co/functions/v1/onekit/kits/onekit-chatgpt.zip)을 사용하세요. 권한이 없다면 [고정본 텍스트](https://dzikhqbqrrkqssfftsqs.supabase.co/functions/v1/onekit/kits/onekit.txt)를 프로젝트에 추가하세요.
- Claude에서는 맞춤 커넥터에 아래 주소를 등록하세요. [파일형 스킬](https://dzikhqbqrrkqssfftsqs.supabase.co/functions/v1/onekit/kits/onekit-claude.zip)도 제공합니다.
- Gemini 한국 사용자는 웹의 스킬 만들기에서 [SKILL.md](https://dzikhqbqrrkqssfftsqs.supabase.co/functions/v1/onekit/kits/SKILL.md)를 업로드하세요. 맞춤 앱 연동은 Google의 국가·언어·계정 조건이 적용됩니다.

Streamable HTTP 원격 MCP 주소는 `https://dzikhqbqrrkqssfftsqs.supabase.co/functions/v1/onekit/mcp`입니다. 로그인 없이 조회 도구 한 개만 제공하며 입력은 실험 코드 한 개입니다. AI 도구에 따라 연결 메타데이터도 전송될 수 있습니다. 파일형 스킬과 텍스트는 실시간 동기화 없이 합성 실험 4종을 담은 고정본입니다. 새 채팅 연동에는 제보 기능이 없습니다.

## 설치

Python 3.10 이상이 필요합니다. 플러그인과 ZIP 중 한 방식만 선택하세요. 공식 스토어 등록 없이 Makisten의 공개 GitHub 저장소에서 직접 배포합니다.

### 플러그인으로 연결

Git과 해당 AI의 명령줄 도구가 설치돼 있으면 터미널에서 사용할 도구의 두 줄을 순서대로 실행하세요.

**Codex**

```sh
codex plugin marketplace add makisten/onekit
codex plugin add onekit@makisten-onekit
```

**Claude Code**

```sh
claude plugin marketplace add makisten/onekit
claude plugin install onekit@makisten-onekit
```

AI 도구를 다시 열고 새 대화에서 작업을 요청하세요. 제거는 해당 도구의 플러그인 관리 화면에서 할 수 있습니다.

### ZIP으로 스킬만 설치

ZIP 압축을 풀고 install.py가 있는 폴더에서 사용할 명령 하나를 실행하세요. macOS, Linux에서는 환경에 따라 python3를 사용하세요.

| 사용 환경 | 설치 명령 | 설치 위치 |
| --- | --- | --- |
| Codex | `python install.py codex` | `~/.agents/skills/onekit` |
| Claude Code | `python install.py claude` | `~/.claude/skills/onekit` |

설치 코드는 로컬에 파일 4개를 복사합니다. 직접 설치하려면 onekit 폴더를 해당 위치로 복사하세요. 새 대화에서 “Python CSV에서 큰따옴표 안 쉼표까지 나뉘는데 확인해 줘”라고 요청하세요. 필요할 때 Codex에서 `$onekit`, Claude Code에서 `/onekit`으로 지정할 수 있습니다. 자동 선택과 실행·네트워크 허용은 AI 도구 설정에 따라 달라집니다.

업데이트는 새 ZIP에서 같은 명령 끝에 `--update`를 붙입니다. 기존 무료판은 스킬 경로 밖에 백업됩니다. 삭제는 위 설치 폴더만 제거하면 됩니다. 제보를 철회하려면 삭제 전에 진행하세요. 이 저장소는 스킬 직접 배포용입니다. 플랫폼 공식 등록이나 비용 절감 효과를 보증하지 않습니다.

## 지원 범위

FFmpeg 무음 추가·30→24fps 변환, Python CSV의 UTF-8 BOM·인용된 쉼표를 다룹니다. 4종 모두 합성 입력으로 확인한 실험입니다. 환경과 적용 제한을 대조하고 현재 결과를 따로 검증하세요. 현행 법령·서식은 담당 기관 원문을 확인하세요.

## 데이터 처리

- 조회할 때는 미리 정한 항목 코드 하나를 HTTPS로 전송합니다. 스킬은 질문·대화·파일을 자동 첨부하지 않습니다. 서버는 호출량 제한에 접속 주소를 분 단위로 바꿔 해시한 값을 사용합니다. 호스팅 서비스의 접속 로그가 별도로 남을 수 있습니다.
- 제보는 선택 사항입니다. AI가 작업 후 만든 목표, 환경, 시도, 검증 결과, 적용 한계를 검토하고 해당 요약의 외부 전송에 명시적으로 동의해야 합니다. 이름·인증값·개인정보·고객 및 업무 자료를 보내지 마세요. 필터로 모든 민감 정보를 판별할 수 없습니다.
- 운영자가 제보를 비공개로 검토합니다. 서울 Supabase 서버의 접수 데이터는 30일 경과 후 5분 간격으로 삭제를 시도합니다. 운영 DB 삭제가 호스팅 제공자의 로그·백업까지 즉시 삭제하는 것은 아닙니다. 제보는 자동 공개하거나 학습시키지 않습니다.
- 철회하려면 원래 기기에서 AI에 “ONEKIT 제보 접수번호 …를 철회해 줘”라고 요청하세요. `~/.onekit/receipts`의 철회용 파일을 분실하면 직접 철회하기 어렵습니다. 파일 내용이나 민감한 사항은 공개 이슈에 올리지 마세요.
