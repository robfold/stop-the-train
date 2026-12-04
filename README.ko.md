# stop-the-train

[English](README.md) · 한국어

에이전트 일의 단계마다 앞에 관문을 둡니다. 관문은 Go만큼 쉽게 Hold와 Kill도 냅니다. 단계를 몇 개 거쳐 보내기, 공개, 배포로 나가는 에이전트 일에 쓰는 스킬입니다. 이런 일에서는 검토 지점이 일이 그냥 지나가는 정거장이 되기 쉽습니다.

- **기준은 일보다 먼저 옵니다.** 관문마다 산출물, 기준, 판정자를 카드에 적습니다. 카드는 그 관문이 판정할 단계가 시작하기 전에 씁니다. 카드를 바꾸면 새 판이 되고, 관문을 다시 돌립니다.
- **일한 쪽은 판정하지 않습니다.** 단계를 한 에이전트는 그 관문을 판정하지 않습니다. 처음 Go를 준 쪽 혼자 계속 여부를 정하지도 않습니다.
- **판정자는 세 종류입니다.** 필수 칸 확인과 원본 기록 대조는 에이전트가 스스로 넘기는 기계 관문입니다. 바깥 단계(보내기, 공개, 공유, 권한 주기, 결제, 삭제, 배포)는 사람이 자기 계정으로 정합니다.
- **관문은 한 번 일부러 깹니다.** 실제 일을 흘리기 전에 기계 관문마다 틀린 입력 하나를 넣습니다. 관문이 그것을 멈춰야 합니다. 통과시키면 죽은 관문입니다.
- **상태가 아니라 실물입니다.** 단계는 파일, 출력, 기록 링크를 넘기며 끝납니다. "다 됐습니다", "90%", 도구의 성공 한 줄은 관문을 넘지 못합니다.
- **판정은 넷, 기록은 하나입니다.** Go, Go with conditions, Hold(무엇을, 누구에게서, 언제 다시 볼지), Kill(이유)입니다. 판정마다 기록에 한 줄을 덧붙입니다. 단계는 그 줄로만 바뀝니다.
- **줄을 멈춥니다.** 관문이 Hold나 Kill을 내면 그 뒤의 것은 움직이지 않습니다. 누구도 그 관문을 돌아가지 않습니다.

## 생김새

```
줄의 크기: none / lite / full
→ 관문 카드 먼저: 산출물, 반드시 넘을 기준, 넘으면 좋은 기준, 판정자
→ 판정자: fields / machine / human (바깥 단계 앞에는 늘 사람)
→ 관문을 한 번 깨기: 틀린 입력을 멈춰야 한다
→ 단계 돌리기: 상태 문장이 아니라 실물을 넘긴다
→ 판정: Go / Go with conditions / Hold / Kill, 기록에 한 줄
→ 줄 멈추기, 닫기, 비용과 바뀐 것 재기
```

| 참고 문서 | 정하는 것 |
|---|---|
| [gate-card.md](skills/stop-the-train/references/gate-card.md) | 관문의 자리, 카드의 칸, 반드시 넘을 기준과 넘으면 좋은 기준, 기계로 확인할 기준, 판, 줄의 크기 |
| [gatekeepers.md](skills/stop-the-train/references/gatekeepers.md) | 관문 세 종류, 판정할 수 있는 쪽, 사람 관문, 관문을 한 번 깨기 |
| [decisions.md](skills/stop-the-train/references/decisions.md) | 두 질문, 판정 넷, 전이 기록, 관문의 함정, Kill, 줄 멈추기, 재기 |
| [team.md](skills/stop-the-train/references/team.md) | 팀으로 줄 돌리기: 역할, 대장, 단계 상태, 순찰, 예측, 팀 위의 팀 |
| [sources.md](skills/stop-the-train/references/sources.md) | 일어난 일에서 나온 규칙, 미리 정한 규칙, 읽은 절 |

[check_line.py](skills/stop-the-train/scripts/check_line.py)는 줄의 관문 카드와 덧붙이기만 하는 판정 기록을 검사합니다. Python 표준 라이브러리만 씁니다.

```
python3 skills/stop-the-train/scripts/check_line.py \
  skills/stop-the-train/assets/line.example.json \
  skills/stop-the-train/assets/transitions.example.jsonl
```

스킬의 한국어 본문은 [SKILL.ko.md](skills/stop-the-train/SKILL.ko.md)와 [sources.ko.md](skills/stop-the-train/references/sources.ko.md)에 있습니다. 에이전트는 영어 `SKILL.md`만 읽습니다.

## 설치

Claude Code:

```
/plugin marketplace add robfold/stop-the-train
/plugin install stop-the-train@stop-the-train
```

다른 에이전트는 [skills CLI](https://skills.sh)로 설치합니다.

```
npx skills add robfold/stop-the-train
```

또는 [`skills/stop-the-train/`](skills/stop-the-train/) 폴더를 에이전트의 스킬 폴더에 복사합니다(Claude Code는 `~/.claude/skills/`).

## 사용

에이전트에게 "관문 넣어", "스테이지게이트로 해", "내보내기 전에 고 킬 판정해"라고 말하거나 직접 부릅니다.

```text
$stop-the-train 매주 월요일 에이전트가 지난주 변경 기록으로 고객 소식지를 쓰고 보낸다. 다음 실행 전에 관문을 넣어 줘.
```

스킬은 이렇게 움직입니다.

1. 마지막 바깥 단계까지 단계를 적고 줄의 크기를 정합니다.
2. 관문마다 그 관문이 판정할 단계가 시작하기 전에 카드를 씁니다.
3. 관문마다 판정자를 정합니다. 바깥 단계 앞에는 늘 사람을 둡니다.
4. 기계 관문마다 틀린 입력을 넣고 관문이 멈추는 것을 보여 줍니다.
5. 단계를 돌리고 카드의 산출물을 넘깁니다.
6. Go, Go with conditions, Hold, Kill을 판정마다 한 줄로 적고 검사기를 돌립니다.
7. Hold나 Kill에서 줄을 멈춥니다. 마지막에는 비용, 바뀐 것, 다음에 바꿀 것 하나를 적고 닫습니다.

Go는 권한을 더하지 않습니다. 보내기, 공개, 배포에는 지금 권한 규칙이 요구하는 승인이 그대로 필요합니다.

## 팀 모드

에이전트 둘 이상이 한 줄을 나눠 하거나 줄이 한 세션보다 오래가면 팀으로 돌립니다([team.md](skills/stop-the-train/references/team.md)).

- **역할은 셋입니다.** 리더는 일을 나누고 카드를 쓰고 합칩니다. 작업자는 단계 하나만 하고, 그 앞 관문을 통과한 산출물로만 맥락을 받습니다. 판정자는 일한 쪽이 아닙니다.
- **대장이 먼저입니다.** 팀 폴더에 `line.json`과 `transitions.jsonl`을 둡니다. 새 팀은 단계를 나눠 주기 전에 만들고, 일 도중 생긴 팀은 그 자리에서 만듭니다.
- **할 일이 있을 때만 깨우는 순찰입니다.** 스케줄러가 검사기의 싼 `--wake` 검사로 대장을 읽습니다. 기한 지난 Hold나 예측, 새 판정, 새로 막힌 단계처럼 주인이 할 일이 있을 때만 대장 주인을 깨웁니다. 주인은 그것을 처리하고 위로 한 줄을 올립니다. 턴이 끝나면 줄을 잊던 에이전트가 더는 잊지 않고, 할 일 없이 깨는 에이전트도 없습니다. 정한 주기로 깨우기는 대비책이고, 기본값이 아닙니다.
- **단계 상태와 예측을 적습니다.** 단계마다 `outcome`, `output`, `state`, `needs`를 둡니다. 관문마다 `eta`에 예측을 쌓고, 검사기가 실제 판정 시각과 견줍니다.
- **팀 위의 팀이 있습니다.** 위 리더는 하위 팀 대장을 읽기만 하고 그 관문을 판정하지 않습니다. 리더 한 명 아래 작업자가 아홉을 넘으면 하위 팀을 떼어 냅니다.

검사기는 순찰용 `WARN` 줄을 냅니다. 다시 볼 때가 지난 Hold, 예측을 넘긴 관문, 자꾸 뒤로 밀리는 예측입니다. `--now`로 견줄 시각을 정합니다.

```
python3 skills/stop-the-train/scripts/check_line.py \
  skills/stop-the-train/assets/team-line.example.json \
  skills/stop-the-train/assets/team-transitions.example.jsonl --now 2026-03-03T16:00:00Z
```

스케줄러에는 `--wake STATE.json`을 씁니다. 지난 스냅숏과 대장을 견주어, 주인이 할 일이 있으면 `WAKE` 줄을 내고 3으로, 없으면 0으로 끝납니다.

```
python3 skills/stop-the-train/scripts/check_line.py line.json transitions.jsonl --wake patrol-state.json || wake-the-owner
```

## 시험

```sh
python3 -m unittest discover -s tests \
  && python3 skills/stop-the-train/scripts/check_line.py skills/stop-the-train/assets/line.example.json skills/stop-the-train/assets/transitions.example.jsonl \
  && python3 skills/stop-the-train/scripts/check_line.py skills/stop-the-train/assets/team-line.example.json skills/stop-the-train/assets/team-transitions.example.jsonl
```

## 출처

규칙은 에이전트 일을 검토 단계에 흘리며 정했습니다. 대상은 구매 요청, 생성 문서, 스킬 공개, 설치였습니다. 그 규칙을 네 자료와 대조했습니다.

- Jeffrey B. Schmidt, "Gate Decisions: The Key to Managing Risk During New Product Development", *The PDMA Handbook of New Product Development* 수록
- Robert G. Cooper, "New Products: What Separates the Winners from the Losers and What Drives Success", *The PDMA Handbook of Innovation and New Product Development* 수록
- Jez Humble·David Farley, *Continuous Delivery*
- Johanna Rothman, *Manage Your Project Portfolio*

[sources.md](skills/stop-the-train/references/sources.md)에 읽은 절, 일어난 일에서 나온 규칙, 미리 정한 규칙을 적었습니다. Stage-Gate®는 R.G. Cooper & Associates와 Stage-Gate International의 등록 상표입니다. 이 프로젝트는 그들과 관계가 없습니다.

## 라이선스

[MIT](LICENSE)
