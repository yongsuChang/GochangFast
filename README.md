# GochangFast API

FastAPI를 사용하여 구현된 고창 게시판 서비스의 REST API 서버입니다. 기존 Spring Boot 프로젝트(`GochangBoot`)의 API 기능을 분석하여 FastAPI로 포팅하였으며, 보안과 효율성을 고려하여 설계되었습니다.

## 주요 특징

- **Read-only (R)**: 조회 기능만 제공하는 전용 API 서버입니다.
- **FastAPI**: 비동기 처리에 최적화된 고성능 Python 프레임워크입니다.
- **AWS Parameter Store 연동**: 데이터베이스 접속 정보를 하드코딩하지 않고 AWS SSM(Parameter Store)에서 안전하게 가져옵니다.
- **보안 강화**:
  - **Rate Limiting**: `slowapi`를 사용하여 API 요청 횟수를 제한합니다. (기본 100회/분)
  - **CORS 설정**: 허용된 도메인에서의 요청만 처리할 수 있도록 구성되었습니다.
  - **환경 변수 관리**: `python-dotenv` 및 `pydantic-settings`를 활용합니다.
  - **입력 유효성 검사**: Pydantic을 통해 데이터 구조를 엄격하게 검증합니다.

## 프로젝트 구조

```text
.
├── main.py          # FastAPI 앱 및 엔드포인트 정의
├── crud.py          # 데이터베이스 조회 로직
├── models.py        # SQLAlchemy DB 모델 (Content, Reply)
├── schemas.py       # Pydantic 데이터 스키마 및 공통 응답 Header
├── database.py      # DB 엔진 및 세션 설정
├── config.py        # 설정 및 AWS Parameter Store 연동 로직
├── .env             # 로컬 환경 설정 파일
└── requirements.txt # 필수 패키지 목록
```

## 시작하기

### 1. 가상환경 설정 및 패키지 설치

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. 환경 설정

`.env` 파일을 작성합니다. AWS Parameter Store를 사용하지 않을 경우 `DATABASE_URL`을 직접 입력할 수 있습니다.

```env
DATABASE_URL=mysql+pymysql://user:password@localhost:3306/dbname
AWS_REGION=ap-northeast-2
# AWS SSM을 건너뛰고 싶을 경우:
# SKIP_AWS_SSM=true
```

### 3. 서버 실행

```bash
uvicorn main:app --reload
```

## 주요 API 엔드포인트

- `GET /api/contents/search`: 게시글 검색 및 목록 조회 (페이징 지원)
- `GET /api/contents/{id}/title`: 특정 게시글의 제목 조회
- `GET /api/replies/byContent/{contentId}`: 특정 게시글에 달린 댓글 목록 조회
- `GET /docs`: Swagger UI를 통한 API 문서 확인

## 참고 사항

이 프로젝트는 기존 `GochangBoot` 프로젝트의 데이터베이스 스키마와 응답 형식을 따릅니다.
- 데이터베이스: MySQL
- JSON 응답 형식: `Header` 구조를 포함한 공통 응답 포맷 사용
- 필드 명명 규칙: Snake Case (`spring.jackson.property-naming-strategy=SNAKE_CASE` 준수)
