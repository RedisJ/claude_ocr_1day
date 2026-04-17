# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 프로젝트 개요

영수증 이미지를 업로드하면 Upstage Vision LLM + LangChain으로 OCR 파싱하여 지출을 관리하는 웹앱. **1일 스프린트** 목표로 설계된 사양 기반 프로젝트.

- **기술 스택**: FastAPI (Python) + React (Vite) + TailwindCSS
- **핵심 의존성**: Upstage Vision LLM (`langchain-upstage`), LangChain
- **환경 변수**: `UPSTAGE_API_KEY` (`.env` 파일에 존재)

## 개발 명령어

### Backend (FastAPI)
```bash
# 가상환경 생성 및 의존성 설치
cd backend
python -m venv venv
source venv/Scripts/activate  # Windows
pip install -r requirements.txt

# 개발 서버 실행 (포트 8000)
uvicorn main:app --reload --port 8000

# API 테스트
curl -X POST http://localhost:8000/api/upload -F "file=@../images/starbucks.jpg"
curl http://localhost:8000/api/expenses
curl http://localhost:8000/api/summary
```

### Frontend (React + Vite)
```bash
# 의존성 설치 및 개발 서버 실행 (포트 5173)
cd frontend
npm install
npm run dev

# 프로덕션 빌드
npm run build
```

## 아키텍처

### 디렉토리 구조 (목표 상태)
```
/
├── backend/
│   ├── main.py              # FastAPI 앱, CORS, 라우터 등록
│   ├── routers/
│   │   ├── upload.py        # POST /api/upload
│   │   ├── expenses.py      # GET/PUT/DELETE /api/expenses
│   │   └── summary.py       # GET /api/summary
│   ├── services/
│   │   ├── ocr_service.py   # LangChain + Upstage Vision LLM 파이프라인
│   │   └── storage_service.py  # expenses.json 읽기/쓰기
│   ├── data/
│   │   └── expenses.json    # 영구 저장소 (JSON 배열)
│   └── requirements.txt
└── frontend/
    └── src/
        ├── pages/           # Dashboard, UploadPage, ExpenseDetail
        ├── components/      # DropZone, ParsePreview, ExpenseCard 등
        ├── api/
        │   └── axios.js     # Axios 인스턴스 + API 호출 함수
        └── App.jsx          # React Router 설정 (/, /upload, /expense/:id)
```

### 데이터 흐름
1. 이미지 업로드 → Base64 인코딩 → `POST /api/upload`
2. `ocr_service.py`: LangChain Chain → Upstage Vision LLM → JSON OutputParser
3. 파싱 결과 → `ParsePreview` 컴포넌트에서 사용자 편집 가능
4. 저장 시 `expenses.json` 추가 + localStorage 백업
5. Dashboard: `GET /api/expenses` + `GET /api/summary`로 렌더링

### OCR 서비스 핵심 패턴
```python
# ocr_service.py 패턴
from langchain_upstage import ChatUpstage
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser

chain = prompt | ChatUpstage(model="solar-pro") | JsonOutputParser()
```

## API 엔드포인트

| Method | Path | 설명 |
|--------|------|------|
| POST | `/api/upload` | 영수증 이미지 OCR 파싱 |
| GET | `/api/expenses` | 지출 목록 조회 (날짜 필터 가능) |
| GET | `/api/expenses/{id}` | 단건 조회 |
| PUT | `/api/expenses/{id}` | 지출 수정 |
| DELETE | `/api/expenses/{id}` | 지출 삭제 |
| GET | `/api/summary` | 합계/월별/카테고리별 통계 |

## 데이터 스키마

```json
{
  "id": "uuid4",
  "date": "YYYY-MM-DD",
  "store_name": "상호명",
  "category": "식비|교통|쇼핑|의료|문화|기타",
  "total_amount": 15000,
  "items": [{"name": "아이템명", "price": 5000, "quantity": 1}],
  "payment_method": "신용카드|체크카드|현금",
  "image_path": "uploads/uuid.jpg",
  "created_at": "ISO8601",
  "raw_text": "원본 OCR 텍스트"
}
```

## UI 컴포넌트 규칙

- **색상 테마**: Primary `#2563EB` (blue-600), 카테고리별 Badge 색상 고정
- **파일 업로드 제한**: JPG/PNG/PDF, 최대 10MB
- **Toast 알림**: 성공(초록)/오류(빨강), 3초 자동 소멸
- **ProgressBar**: OCR 처리 중 단계별 표시 (업로드 → 분석 → 완료)

## 주요 사양 문서

- `프로그램개요서_영수증_지출관리앱.md` — 기술 아키텍처 개요
- `PRD_영수증_지출관리앱.md` — 상세 요구사항 (API, 컴포넌트, 배포 포함)
- `images/` — 테스트용 영수증 샘플 이미지 (emart, starbucks, CU, CGV 등 11종)
