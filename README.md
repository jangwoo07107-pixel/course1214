# course1214

2026년 12월 14일 수업 실습 저장소입니다.

## 개발 환경

| 항목 | 내용 |
| --- | --- |
| OS | Windows 11 Pro |
| Python | 3.13.14 |
| 가상환경 | `venv` (`.venv/`) |

## 시작하기

### 1. 저장소 복제

```bash
git clone <저장소 URL>
cd course1214
```

### 2. 가상환경 생성 및 활성화

```powershell
# 가상환경 생성
python -m venv .venv

# 활성화 (PowerShell)
.\.venv\Scripts\Activate.ps1

# 활성화 (Git Bash)
source .venv/Scripts/activate
```

> PowerShell에서 실행 정책 오류가 나면 `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`를 한 번 실행하세요.

### 3. 패키지 설치

```bash
pip install -r requirements.txt
```

> 아직 설치한 패키지가 없습니다. 패키지를 설치하면 `pip freeze > requirements.txt`로 목록을 저장합니다.

## 프로젝트 구조

```
course1214/
├── .venv/          # 파이썬 가상환경 (Git에 올리지 않음)
├── .gitignore
└── README.md
```

## 실습 진행 기록

### 1. 가상환경 설정
- 실습 폴더 `course1214`에 Python 3.13 가상환경 `.venv`를 만들었습니다.
- GitHub 업로드를 위해 `README.md`와 `.gitignore`를 추가했습니다.
