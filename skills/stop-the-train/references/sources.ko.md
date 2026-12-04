# 출처 (한국어)

영어 정본은 [sources.md](sources.md)다.

## 실제 사례

규칙은 한 사람이 에이전트 일을 검토 단계에 흘리면서 정했다. 대상은 구매 요청, 생성 문서, 스킬 공개, 설치였다. 그 검토 단계 가운데 많은 수가 처음에는 일이 그냥 지나가는 정거장이었다.

일어난 일에서 나온 규칙:

| 규칙 | 일어난 일 |
|---|---|
| Hold는 기다리는 것을 적는다 ([decisions.md](decisions.md)) | 에이전트가 다음 할 일을 예고만 하고 턴을 끝내려 했다. 종료 훅이 그 종료를 막았다. 턴은 일을 끝내거나, 깨울 시각을 예약하거나, 객관식 질문을 내야 끝났다. 예고는 판정이 아니다. |
| Hold는 기다리는 것을 적는다 | 관리 경로 밖에서 설정 하나가 바뀌어 설치가 정책 변경 검사에서 멈췄다. 설치는 Owner의 선택을 기다리는 Hold로 남았다. Owner가 그 설정을 그대로 두고 기록하기로 정한 뒤에 풀렸다. |
| 기준은 일보다 먼저 온다 (2단계) | 브라우저 훅이 프로필 이름 없이 새 작업 공간을 여는 것을 막았다. 검사가 단계를 열기 전에 돌았으므로 버릴 일이 없었다. |
| 관문을 한 번 일부러 깬다 ([gatekeepers.md](gatekeepers.md)) | 생성한 약정서에 다른 사람 이름이 들어갔다. 원본 기록과의 기계 대조가 넷째 단계에서 그것을 멈췄다. 밖으로 나가기 전이었다. 일부러 넣어 볼 만한 결함이 바로 이런 것이다. |
| Go만 낼 수 있는 관문은 정거장이다 | 스킬 묶음을 공개하기 전에 누출 검사가 비공개 이름을 찾았다. 보조 에이전트가 테스트에 써 넣은 것이었다. 검사가 push를 멈췄고, 이름을 먼저 뺐다. |
| 닫힌 관문을 돌아가지 않는다 | 에이전트가 다른 계정의 폴더에 스킬 링크를 걸려다 내용 가드에 막혔다. 에이전트는 다른 길을 찾지 않았다. Owner가 변경을 읽고 직접 링크를 걸었다. |
| 바깥 단계는 사람이 자기 이름으로 정한다 | 구매 판의 첫 설계는 모든 관문에 사람을 두었다. Owner는 반복 관문을 기계 대조로 바꿨다. 사람은 맞지 않는 줄만 보고, 돈을 쓰는 단계만 정한다. |
| 대장이 먼저고, 순찰이 그것을 읽는다 ([team.md](team.md)) | 여러 에이전트 팀이 적어 둔 줄도 관문도 없이 일했다. 에이전트마다 단계를 시작하고 턴을 끝낸 뒤 그 일을 잃었다. Owner의 말은 "하다가 까먹고 하다가 까먹고"였다. 대화 밖에는 무엇이 열려 있는지 적힌 곳이 없었다. |
| 순찰은 싼 검사를 먼저 돌리고, 할 일이 있을 때만 주인을 깨운다 ([team.md](team.md)) | 처음 순찰은 모든 팀의 대장 주인을 같은 시계에 맞춰 정한 주기로 깨웠다. 하루 약 3,200번이었고, 대부분 할 일이 없었다. 규칙을 바꾼 날 14:05에 여럿이 쓰는 비밀번호 금고가 에이전트들을 로그아웃시켰다. Owner는 왜 자꾸 순찰을 도느냐고 물었고, 고른 답은 할 일 있을 때만 깨우기였다. |
| 작업자가 아홉을 넘으면 하위 팀을 떼어 낸다 ([team.md](team.md)) | 한 번에 다 읽지 못할 만큼 직속 작업자가 많은 리더는 그중 일부를 놓쳤다. 작업자를 다른 팀으로 옮기면 맥락이 끊겼다. 같은 팀 안에 중간 리더를 세우면 맥락이 남았다. |

미리 정한 규칙과 그 이유:

| 규칙 | 이유 |
|---|---|
| 일한 쪽은 판정하지 않는다 | 일을 한 사람은 그 일에 정이 든다. 시작을 승인한 사람은 그 일을 가장 멈추지 못한다(읽은 자료 참고). |
| 상태가 아니라 실물이다 | 상태 문장은 언제든 쓸 수 있다. 파일, 출력, 기록은 있거나 없다. |
| 통과한 것을 올린다 | 관문 뒤에 다시 만든 것은 관문이 확인한 것과 다른 물건이다. |
| 들인 비용은 이유가 아니다 | 쓴 것은 어느 쪽이든 돌아오지 않는다. 정하는 것은 다음 단계에 쓸 것뿐이다. |
| 관문은 확인을 더할 뿐 권한을 더하지 않는다 | 관문은 일이 준비됐는지를 정한다. 에이전트가 권한 밖에서 움직여도 되는지는 정하지 않는다. |
| 있는지가 아니라 값을 대조한다 ([gate-card.md](gate-card.md)) | "칸이 있다", "개수가 같다"는 값이 틀린 일도 통과시킨다. |
| 받는 사람으로 확인한다 ([gatekeepers.md](gatekeepers.md)) | Owner나 관리자 계정은 받는 사람이 못 보는 것을 본다. 그래서 받는 사람이 걸릴 관문도 통과한다. |
| 마지막 관문 뒤에 잰다 ([decisions.md](decisions.md)) | 재지 않는 줄은 처음 만든, 시험하지 않은 관문을 그대로 쓴다. |
| 작업자는 관문 산출물로만 맥락을 받는다 ([team.md](team.md)) | 관문이 확인한 것만 누군가 보증한 맥락이다. 리더의 대화를 읽는 작업자는 어떤 관문도 보지 않은 결정을 함께 가져온다. |
| 위 리더는 읽고, 판정하지 않는다 ([team.md](team.md)) | 팀 위의 판정자는 다시 처음 Go를 준 쪽이 되고, 산출물에서 가장 멀다. |
| 예측은 남기고 실제와 견준다 ([team.md](team.md)) | 덮어쓴 예측으로는 그것이 점점 커지는지 보이지 않는다(읽은 자료의 Schmidt 참고). |

## 읽은 자료

아래 절은 이 스킬을 만들려고 O'Reilly Learning에서 읽었다. 책은 실물 제품 개발과 소프트웨어 출시를 다룬다. 그것을 코딩 에이전트에 옮긴 것은 이 스킬의 해석이다. 저자들은 그렇게 주장하지 않는다.

| 자료 | 읽은 절 | 이 스킬에서 쓰인 곳 |
|---|---|---|
| Jeffrey B. Schmidt, "Gate Decisions: The Key to Managing Risk During New Product Development", Kenneth B. Kahn 편, *The PDMA Handbook of New Product Development* 2판 21장 (Wiley, 2004) | 21.1 Introduction, 21.2 Gates Types and Their Components, 21.3 Why Are Good Gate Decisions Vital?, 21.4 Improving Gate Decisions, 21.5 Summary | 검토 지점을 급행열차에 빗댄 Robert G. Cooper의 말을 인용했다. 스킬 이름과 첫째 실패가 여기서 왔다. 관문의 세 부분(산출물, 기준, 판정), 경직 관문과 유연 관문, 반드시 넘을 기준과 넘으면 좋은 기준([gate-card.md](gate-card.md)). 기준은 판정자가 미리 글로 정한다(2단계). 판정자는 일한 쪽과 다르고, 처음 Go를 준 쪽이 가장 멈추지 못한다([gatekeepers.md](gatekeepers.md)). 판정자 여럿이 한 명보다 낫고, 산출물을 미리 보내는 서면 검토가 낫다. 새 일일수록, 출시에 가까울수록 관문을 늘린다(크기). go, stop, hold, 느린 판정과 미지근한 판정, 두 종류의 오류, 점점 커지는 예측, 매몰 비용([decisions.md](decisions.md)). |
| Robert G. Cooper, "New Products: What Separates the Winners from the Losers and What Drives Success", Charles H. Noble·Ludwig Bstieler 편, *The PDMA Handbook of Innovation and New Product Development* 4판 1장 (Wiley, 2023) | 1.5.1 A Multistage, Disciplined Idea-to-Launch Gated Process; 1.5.2 Portfolio Management to Make the Right R&D Investment Decisions; 1.5.4 Integrating Agile Development into the NP Process | 단계마다 앞에 서는 관문, 품질 관리와 Go/Kill 지점, 관문의 두 질문([decisions.md](decisions.md)). 자원을 붙이는 관문, 약한 일을 멈춰 그 자원을 더 나은 일로 옮기는 것([gate-card.md](gate-card.md)). 작고 위험이 낮은 일용 Lite·XPress 판(1단계). 일관된 기준이 없고 멈출 의지가 없는 것이 흔한 평가 실패라는 점(규칙). |
| Jez Humble·David Farley, *Continuous Delivery* (Addison-Wesley, 2010) | 5장 Anatomy of the Deployment Pipeline: Deployment Pipeline Practices (Only Build Your Binaries Once; If Any Part of the Pipeline Fails, Stop the Line), The Commit Stage, The Automated Acceptance Test Gate, Manual Testing, Nonfunctional Testing | 통과한 바로 그 산출물을 올린다(5단계). 어느 단계든 실패하면 줄을 멈춘다([decisions.md](decisions.md)). 자동 관문을 먼저 두고, 결과가 판단의 문제일 때만 사람이 정한다([gatekeepers.md](gatekeepers.md)). 돌아가는 것보다 옳은 길이 더 쉬운 파이프라인(규칙). |
| Johanna Rothman, *Manage Your Project Portfolio* 2판 (Pragmatic Bookshelf, 2016) | 4장 Evaluate Your Projects: Decide to Commit, Kill, or Transform the Project; Kill a Project (Don't Recommit Because of Sunk Cost 포함); How to Kill a Project and Keep It Dead; Kill Doomed Projects | Kill은 모든 활동을 멈춘다. 정리는 짧고 기한이 있다. 미뤄 둔 일은 정한 주기로 다시 본다. 매몰 비용은 다시 승인할 이유가 아니다. "90% 됐다"([decisions.md](decisions.md)). Rothman은 phase-gate를 가치 데이터가 늦게 나오는 직렬 방식으로 분류한다. 이 스킬은 그것을 관문이 다 만든 층이 아니라 처음부터 끝까지 도는 조각을 판정해야 하는 이유로 읽는다. |

쓰지 않은 것: Robert G. Cooper의 단독 저서는 O'Reilly 카탈로그에 없다. 위 절에 없는 판정 결과도 쓰지 않았다. Stage-Gate®는 R.G. Cooper & Associates와 Stage-Gate International의 등록 상표다. 이 스킬은 그들과 관계가 없다.

## 함께 쓰는 스킬

- [show-the-proof](https://github.com/robfold/show-the-proof): 관문의 증거를 싣는 PR 본문을 쓴다.
