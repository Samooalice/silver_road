# 실버로드 (Silverroad) 홈페이지

요양산업 통합 플랫폼 - 창업부터 운영까지 원스톱 솔루션

## 📋 프로젝트 개요

실버로드는 한국의 급성장하는 요양산업 시장을 선도할 혁신 플랫폼입니다.
- 2030년 168조 원 규모 전망
- B2B 중심 디지털 플랫폼
- AI 기반 예측 및 전문가 매칭

## 🚀 시작하기

### 필요 조건
- Python 3.10+
- PostgreSQL 13+ (운영환경)
- Node.js 18+ (Tailwind CSS)

### 설치

1. **저장소 클론**
```bash
git clone <repository-url>
cd sr_deploy
```

2. **가상환경 생성 및 활성화**
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

3. **패키지 설치**
```bash
pip install -r requirements/development.txt
```

4. **환경변수 설정**
```bash
cp .env.example .env
# .env 파일을 편집하여 필요한 값 설정
```

5. **데이터베이스 마이그레이션**
```bash
python manage.py migrate
```

6. **슈퍼유저 생성**
```bash
python manage.py createsuperuser
```

7. **개발 서버 실행**
```bash
python manage.py runserver
```

브라우저에서 http://127.0.0.1:8000 접속

## 📁 프로젝트 구조

```
sr_deploy/
├── config/                 # 프로젝트 설정
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── apps/                   # Django 앱들
│   ├── core/              # 핵심 기능 (홈페이지)
│   ├── solutions/         # 솔루션 소개
│   ├── cases/             # 성공 사례 (Phase 2)
│   ├── blog/              # 지식 센터 (Phase 2)
│   ├── contacts/          # 상담/문의
│   ├── accounts/          # 회원 관리 (Phase 2)
│   └── about/             # 회사 소개
├── static/                # 정적 파일
│   ├── css/
│   ├── js/
│   └── images/
├── media/                 # 업로드 파일
├── templates/             # 전역 템플릿
└── requirements/          # 의존성 패키지
```

## 🎯 개발 로드맵

### Phase 1 - MVP (4주) ✅
- [x] 프로젝트 구조 설계
- [ ] 홈페이지 (Hero + 타겟 세그먼트)
- [ ] 솔루션 소개 페이지
- [ ] 회사 소개
- [ ] 상담 신청 폼
- [ ] 기본 관리자 대시보드

### Phase 2 (8주)
- [ ] 나머지 솔루션 페이지들
- [ ] 성공 사례 (3개)
- [ ] 지식 센터 블로그
- [ ] 회원가입/로그인
- [ ] SEO 최적화

### Phase 3 (12주+)
- [ ] 인터랙티브 데모
- [ ] 회원 전용 대시보드
- [ ] 결제 시스템
- [ ] 고급 필터링/검색

## 🛠️ 주요 기술 스택

- **Backend**: Django 4.2+
- **Database**: PostgreSQL (운영), SQLite (개발)
- **Frontend**: Tailwind CSS, Alpine.js
- **Deployment**: Gunicorn, Nginx

## 📱 주요 기능

### 타겟 고객
1. 예비 창업자 - 요양원 설립 지원
2. 시설 운영자 - 스마트 운영관리
3. 투자자 - 투자 플랫폼
4. 공공기관 - 정책 연계

### 핵심 솔루션
- 요양원 설립 지원 (인허가, 설계/시공, 자금조달)
- 스마트 운영관리 (공단평가, 직원관리, 재무분석)
- 투자 플랫폼 (수익성 분석, 시장조사, 매칭)
- 디지털 전환 (AI 예측, 자동화 시스템)

## 🎨 디자인 시스템

### 브랜드 컬러
- **주색상**: 네이비 블루 (#1E3A8A) - 신뢰
- **보조색상**: 따뜻한 오렌지 (#F59E0B) - 혁신
- **액센트**: 민트 그린 (#10B981) - 성장

### 타이포그래피
- 한글: Noto Sans KR
- 영문: Inter
- 최소 폰트: 16px (중장년층 고려)

### 접근성
- 명암비 4.5:1 이상
- 터치 타겟 44x44px
- 명확한 아이콘 + 텍스트 레이블

## 📊 SEO 전략

- 네이버 SEO 최적화 (시장 점유율 59%)
- 메타 태그 완벽 설정
- 구조화된 데이터 (Schema.org)
- 사이트맵 자동 생성

## 🧪 테스트

```bash
# 전체 테스트 실행
pytest

# 특정 앱 테스트
pytest apps/core/tests/

# 커버리지 확인
pytest --cov=apps
```

## 📝 코드 품질

```bash
# Black 포맷팅
black apps/

# Flake8 린팅
flake8 apps/

# isort 임포트 정렬
isort apps/
```

## 🔐 보안

- CSRF Protection
- XSS Prevention
- SQL Injection 방어
- HTTPS 강제 (운영환경)
- 민감 정보 환경변수 관리

## 📞 문의

- **이메일**: info@silverroad.co.kr
- **전화**: 1577-XXXX
- **주소**: 대전광역시 유성구 테크노3로 65, 343호

## 📄 라이선스

Copyright © 2025 ㈜실버로드. All rights reserved.

---

**실버로드와 함께 성공적인 요양 사업을 시작하세요!**
