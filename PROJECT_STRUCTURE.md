# 실버로드 홈페이지 Django 프로젝트 구조

## 프로젝트 개요
- **프로젝트명**: silverroad
- **Django 버전**: 4.2+
- **데이터베이스**: PostgreSQL
- **프론트엔드**: Tailwind CSS + Alpine.js

## Django 앱 구조

### 1. core (핵심 기능)
**목적**: 사이트 전반의 공통 기능
- 홈페이지
- 네비게이션
- Footer
- 공통 유틸리티
- SEO 메타 관리

**주요 모델**:
- `SiteSettings`: 사이트 전역 설정
- `SEOMeta`: 페이지별 SEO 메타데이터
- `PartnerLogo`: 파트너 로고

### 2. solutions (솔루션 소개)
**목적**: 4가지 핵심 솔루션 관리
- 요양원 설립 지원
- 스마트 운영관리
- 투자 플랫폼
- 디지털 전환

**주요 모델**:
- `Solution`: 솔루션 기본 정보
- `SolutionFeature`: 솔루션 기능/특징
- `ProcessStep`: 4단계 프로세스
- `PricingPlan`: 가격 정보

### 3. cases (성공 사례)
**목적**: 케이스 스터디 관리

**주요 모델**:
- `CaseStudy`: 성공 사례
- `CaseChallenge`: 도전 과제
- `CaseSolution`: 제공 솔루션
- `CaseResult`: 결과/성과
- `CaseCategory`: 카테고리 (업종별/지역별)

### 4. blog (지식 센터)
**목적**: 콘텐츠 마케팅 및 SEO

**주요 모델**:
- `Post`: 블로그 포스트
- `Category`: 카테고리
- `Tag`: 태그
- `Author`: 작성자
- `DownloadResource`: 다운로드 자료

### 5. contacts (상담/문의)
**목적**: 리드 생성 및 관리

**주요 모델**:
- `ConsultationRequest`: 상담 신청
- `ContactInquiry`: 일반 문의
- `Newsletter`: 뉴스레터 구독

### 6. accounts (회원 관리)
**목적**: 사용자 인증 및 권한 관리

**주요 모델**:
- `CustomUser`: 확장된 사용자 모델
- `UserProfile`: 프로필 정보
- `Membership`: 멤버십 등급 (7단계)

### 7. about (회사 소개)
**목적**: 회사 정보 관리

**주요 모델**:
- `CompanyInfo`: 회사 정보
- `TeamMember`: 팀원 소개
- `Timeline`: 회사 연혁

### 8. dashboard (관리자 대시보드)
**목적**: Phase 1 기본 관리 기능

**주요 기능**:
- 상담 신청 관리
- 콘텐츠 현황
- 기본 통계

## 프로젝트 디렉토리 구조

```
silverroad/
├── config/                      # 프로젝트 설정
│   ├── __init__.py
│   ├── settings/
│   │   ├── __init__.py
│   │   ├── base.py             # 공통 설정
│   │   ├── development.py      # 개발 환경
│   │   └── production.py       # 운영 환경
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── apps/                        # Django 앱들
│   ├── core/
│   │   ├── migrations/
│   │   ├── templates/
│   │   │   └── core/
│   │   │       ├── base.html
│   │   │       ├── home.html
│   │   │       └── partials/
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── admin.py
│   │   └── context_processors.py
│   │
│   ├── solutions/
│   │   ├── migrations/
│   │   ├── templates/
│   │   │   └── solutions/
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   └── admin.py
│   │
│   ├── cases/
│   ├── blog/
│   ├── contacts/
│   ├── accounts/
│   ├── about/
│   └── dashboard/
│
├── static/                      # 정적 파일
│   ├── css/
│   │   ├── input.css           # Tailwind 입력
│   │   └── output.css          # Tailwind 출력
│   ├── js/
│   │   ├── main.js
│   │   └── alpine-components/
│   ├── images/
│   │   ├── logos/
│   │   ├── icons/
│   │   └── case-studies/
│   └── fonts/
│
├── media/                       # 업로드 파일
│   ├── case-studies/
│   ├── blog/
│   └── downloads/
│
├── templates/                   # 전역 템플릿
│   └── errors/
│       ├── 404.html
│       └── 500.html
│
├── requirements/
│   ├── base.txt
│   ├── development.txt
│   └── production.txt
│
├── manage.py
├── tailwind.config.js
├── package.json
├── .env.example
└── README.md
```

## URL 구조 (SEO 최적화)

```python
# 홈페이지
/                                # 메인 홈

# 솔루션
/solutions/                      # 솔루션 목록
/solutions/establishment/        # 요양원 설립 지원
/solutions/smart-operation/      # 스마트 운영관리
/solutions/investment/           # 투자 플랫폼
/solutions/digital-transformation/  # 디지털 전환

# 고객별 서비스
/for/entrepreneurs/              # 예비 창업자
/for/operators/                  # 시설 운영자
/for/investors/                  # 투자자
/for/public/                     # 공공기관

# 성공 사례
/cases/                          # 전체 사례
/cases/<slug>/                   # 개별 사례
/cases/category/<category>/      # 카테고리별
/cases/region/<region>/          # 지역별

# 지식 센터
/blog/                           # 블로그 목록
/blog/<slug>/                    # 개별 포스트
/blog/category/<category>/       # 카테고리별
/resources/                      # 다운로드 자료
/guides/long-term-care/          # 장기요양보험 가이드

# 회사 소개
/about/                          # 회사 소개
/about/team/                     # 팀 소개
/about/partners/                 # 파트너십

# 문의/상담
/contact/                        # 일반 문의
/consultation/                   # 상담 신청
/pricing/                        # 가격 안내

# 회원
/accounts/login/                 # 로그인
/accounts/signup/                # 회원가입
/accounts/dashboard/             # 마이페이지
```

## 주요 모델 스키마

### Core App

```python
class SiteSettings(models.Model):
    site_name = models.CharField(max_length=100)
    site_tagline = models.CharField(max_length=200)
    contact_email = models.EmailField()
    contact_phone = models.CharField(max_length=20)
    address = models.TextField()
    # SNS
    facebook_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    youtube_url = models.URLField(blank=True)
    # 신뢰 지표
    total_facilities = models.IntegerField(default=27000)
    permit_reduction = models.IntegerField(default=65)  # 65% 단축
    investment_match_rate = models.IntegerField(default=78)  # 78%

class PartnerLogo(models.Model):
    name = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='partners/')
    url = models.URLField(blank=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
```

### Solutions App

```python
class Solution(models.Model):
    SOLUTION_TYPES = [
        ('establishment', '요양원 설립 지원'),
        ('operation', '스마트 운영관리'),
        ('investment', '투자 플랫폼'),
        ('digital', '디지털 전환'),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    solution_type = models.CharField(max_length=20, choices=SOLUTION_TYPES)
    subtitle = models.CharField(max_length=300)
    description = models.TextField()
    hero_image = models.ImageField(upload_to='solutions/')

    # 문제-솔루션-결과 구조
    problem_statement = models.TextField()
    solution_overview = models.TextField()
    expected_results = models.TextField()

    # 가격 정보
    starting_price = models.DecimalField(max_digits=10, decimal_places=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

class ProcessStep(models.Model):
    solution = models.ForeignKey(Solution, on_delete=models.CASCADE)
    step_number = models.IntegerField()
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon = models.CharField(max_length=50)  # Icon class name
```

### Cases App

```python
class CaseStudy(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    client_name = models.CharField(max_length=100)
    client_logo = models.ImageField(upload_to='cases/logos/', blank=True)

    # 상단 요약
    summary = models.TextField()
    key_metric_1_label = models.CharField(max_length=100)
    key_metric_1_value = models.CharField(max_length=100)
    key_metric_2_label = models.CharField(max_length=100)
    key_metric_2_value = models.CharField(max_length=100)

    # 도전 과제
    challenge = models.TextField()

    # 솔루션
    solution_provided = models.TextField()
    timeline = models.CharField(max_length=200)  # e.g., "주차별 진행"

    # 결과
    results = models.TextField()

    # 메타
    category = models.ForeignKey('CaseCategory', on_delete=models.SET_NULL, null=True)
    region = models.CharField(max_length=100)
    industry = models.CharField(max_length=100)

    featured_image = models.ImageField(upload_to='cases/')
    created_at = models.DateTimeField(auto_now_add=True)
    is_featured = models.BooleanField(default=False)
```

### Contacts App

```python
class ConsultationRequest(models.Model):
    INTEREST_AREAS = [
        ('establishment', '요양원 설립'),
        ('operation', '운영 관리'),
        ('investment', '투자'),
        ('other', '기타'),
    ]

    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    interest_area = models.CharField(max_length=20, choices=INTEREST_AREAS)
    region = models.CharField(max_length=100)
    message = models.TextField()

    # 관리
    is_processed = models.BooleanField(default=False)
    processed_at = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
```

## Phase 1 구현 순서

### Week 1: 프로젝트 기반 구축
1. Django 프로젝트 초기화
2. 기본 설정 (PostgreSQL, static files)
3. Tailwind CSS 설정
4. 베이스 템플릿 구조

### Week 2: 코어 기능 및 홈페이지
1. Core 앱: 홈페이지 Hero 섹션
2. 타겟 세그먼트 4개 카드
3. 신뢰 지표 섹션
4. 파트너 로고 섹션

### Week 3: 솔루션 & 회사 소개
1. Solutions 앱: 요양원 설립 지원 페이지
2. About 앱: 회사 소개 페이지
3. 네비게이션 메뉴 완성

### Week 4: 상담 신청 & 관리자
1. Contacts 앱: 상담 신청 폼
2. 기본 관리자 대시보드
3. 테스트 및 버그 수정
4. 배포 준비

## 디자인 시스템 (Tailwind 커스텀)

```javascript
// tailwind.config.js
module.exports = {
  theme: {
    extend: {
      colors: {
        primary: {
          DEFAULT: '#1E3A8A',  // 네이비 블루
          50: '#EFF6FF',
          100: '#DBEAFE',
          // ... 나머지 음영
        },
        secondary: {
          DEFAULT: '#F59E0B',  // 따뜻한 오렌지
        },
        accent: {
          DEFAULT: '#10B981',  // 민트 그린
        }
      },
      fontFamily: {
        sans: ['Noto Sans KR', 'Inter', 'sans-serif'],
      },
      fontSize: {
        'base': '16px',  // 최소 폰트
      },
      minHeight: {
        'touch': '44px',  // 터치 타겟
      },
      minWidth: {
        'touch': '44px',
      }
    }
  }
}
```

## 성능 최적화 전략

1. **이미지 최적화**
   - WebP 포맷 우선
   - Lazy loading
   - Responsive images

2. **CSS/JS 최적화**
   - Tailwind purge CSS
   - JS 번들 최소화
   - Critical CSS 인라인

3. **캐싱**
   - Django template caching
   - Static files versioning
   - CDN 준비 (Phase 2)

4. **데이터베이스**
   - 쿼리 최적화 (select_related, prefetch_related)
   - 인덱싱
   - 커넥션 풀링

## SEO 전략

1. **네이버 최적화**
   - 메타 태그 완벽 설정
   - 구조화된 데이터 (JSON-LD)
   - 사이트맵 자동 생성

2. **기술적 SEO**
   - Semantic HTML
   - Alt 텍스트
   - URL 구조 최적화
   - robots.txt

3. **콘텐츠 SEO**
   - 키워드: "요양원 창업", "요양시설 인허가", "실버산업 투자"
   - 롱테일: "요양원 창업 비용 얼마나", "요양시설 인허가 절차"

## 보안 고려사항

1. CSRF Protection
2. XSS Prevention
3. SQL Injection 방어
4. HTTPS 강제
5. 민감 정보 환경변수 관리
6. Rate Limiting
7. 파일 업로드 검증
