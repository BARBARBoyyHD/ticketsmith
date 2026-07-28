# USER STORIES & SUBTASKS
## HappyMonday
### Platform Penemuan Pekerjaan Berbasis CV

---

| Atribut | Nilai |
|---------|-------|
| Document ID | DOC-HM-US-001 |
| Version | 1.0 |
| Status | Draft |
| Author | Product Team |
| Created | Maret 2026 |
| Last Updated | Maret 2026 |

---

## Changelog

| Version | Tanggal | Author | Perubahan |
|---------|---------|--------|-----------|
| 1.0 | Maret 2026 | Product Team | Versi awal user stories & subtasks |

---

## DAFTAR ISI

1. [Overview](#1-overview)
2. [Kode Konvensi](#2-kode-konvensi)
3. [Modul 1: User Authentication](#3-modul-1-user-authentication)
4. [Modul 2: CV Upload & AI Processing](#4-modul-2-cv-upload--ai-processing)
5. [Modul 3: Job Feed (Swipe)](#5-modul-3-job-feed-swipe)
6. [Modul 4: Saved Jobs](#6-modul-4-saved-jobs)
7. [Summary](#7-summary)

---

## 1. OVERVIEW

Dokumen ini berisi daftar lengkap User Stories dan Subtasks untuk proyek HappyMonday, organized per modul dan sprint. Setiap user story memiliki:

- **Kode User Story** (format: `US-M{modul}-{nomor}`)
- **Kode Subtask** (format: `ST-{user-story-code}-{nomor}`)
- **Acceptance Criteria** (Given-When-Then format)
- **Story Points** (estimasi effort)
- **Priority** (Must Have / Should Have / Nice to Have)

### Total User Stories: 23

| Modul | Must Have | Should Have | Nice to Have | Total |
|-------|-----------|-------------|--------------|-------|
| M1: User Authentication | 4 | 0 | 0 | 4 |
| M2: CV Upload & AI Processing | 6 | 1 | 0 | 7 |
| M3: Job Feed (Swipe) | 7 | 2 | 0 | 9 |
| M4: Saved Jobs | 3 | 1 | 0 | 4 |
| **Total** | **20** | **4** | **0** | **24** |

---

## 2. KODE KONVENSI

### Format Kode

| Tipe | Format | Contoh |
|------|--------|--------|
| **User Story** | `US-M{modul}-{nomor}` | `US-M1-01` |
| **Subtask** | `ST-{user-story-code}-{nomor}` | `ST-US-M1-01-01` |
| **Sprint** | `S{nomor}` | `S1`, `S2` |

### Mapping ke Sprint

| Sprint | Modul | User Stories |
|--------|-------|--------------|
| S1-S2 | M1: User Authentication | US-M1-01 s/d US-M1-04 |
| S3-S4 | M2: CV Upload & AI Processing | US-M2-01 s/d US-M2-07 |
| S5-S6 | M3: Job Feed (Swipe) | US-M3-01 s/d US-M3-09 |
| S7-S8 | M4: Saved Jobs | US-M4-01 s/d US-M4-04 |

### Priority Legend

| Symbol | Priority | Description |
|--------|----------|-------------|
| 🔴 | Must Have | Critical - harus ada untuk MVP |
| 🟡 | Should Have | Important - sebaiknya ada |
| 🟢 | Nice to Have | Optional - bisa ditunda |

---

## 3. MODUL 1: USER AUTHENTICATION

**Sprint:** S1-S2  
**Total Story Points:** 31  
**Total Subtasks:** 16

---

### US-M1-01: Email Registration & Login

**Sebagai** pencari kerja,  
**Saya ingin** mendaftar dan login dengan email dan password,  
**Sehingga** saya bisa mengakses platform HappyMonday.

**Priority:** 🔴 Must Have  
**Story Points:** 8

#### Acceptance Criteria

| # | Criteria (Given-When-Then) |
|---|---------------------------|
| AC-01 | **Given** user berada di halaman signup<br>**When** user mengisi email valid dan password (min 8 karakter)<br>**Then** akun dibuat dan user otomatis login |
| AC-02 | **Given** user belum punya akun<br>**When** user mencoba daftar dengan email yang sudah terdaftar<br>**Then** sistem menampilkan error "Email sudah terdaftar" |
| AC-03 | **Given** user di halaman login<br>**When** user memasukkan email dan password yang benar<br>**Then** user berhasil login dan diarahkan ke halaman upload CV |
| AC-04 | **Given** user di halaman login<br>**When** user memasukkan email atau password yang salah<br>**Then** sistem menampilkan error "Email atau password salah" |
| AC-05 | **Given** user lupa password<br>**When** user klik "Lupa Password"<br>**Then** user diarahkan ke halaman reset password |

#### Subtasks

| Kode | Task | Assignee | Status |
|------|------|----------|--------|
| ST-US-M1-01-01 | Buat database schema untuk User table (id, email, passwordHash, createdAt, updatedAt) dengan index pada email | Backend | ☐ |
| ST-US-M1-01-02 | Implementasi API endpoint POST /api/v1/auth/register dengan validasi email & password | Backend | ☐ |
| ST-US-M1-01-03 | Implementasi password hashing dengan bcrypt (salt rounds: 10) | Backend | ☐ |
| ST-US-M1-01-04 | Implementasi API endpoint POST /api/v1/auth/login dengan JWT token generation | Backend | ☐ |
| ST-US-M1-01-05 | Buat UI halaman Register (form email, password, confirm password) | Frontend | ☐ |
| ST-US-M1-01-06 | Buat UI halaman Login (form email, password, link forgot password) | Frontend | ☐ |
| ST-US-M1-01-07 | Implementasi form validation dengan Zod schema (email format, password min 8 chars) | Full Stack | ☐ |
| ST-US-M1-01-08 | Implementasi error handling dan display error messages di UI | Full Stack | ☐ |
| ST-US-M1-01-09 | Buat unit tests untuk register & login API endpoints | Backend | ☐ |
| ST-US-M1-01-10 | Buat integration tests untuk auth flow | QA | ☐ |

**Definition of Done:**
- [ ] Semua subtasks completed
- [ ] Unit tests pass (>80% coverage)
- [ ] Integration tests pass
- [ ] Code reviewed & approved
- [ ] Deployed to staging

---

### US-M1-02: Google OAuth Login

**Sebagai** pencari kerja,  
**Saya ingin** login dengan Google account,  
**Sehingga** saya bisa login lebih cepat tanpa ingat password.

**Priority:** 🔴 Must Have  
**Story Points:** 8

#### Acceptance Criteria

| # | Criteria (Given-When-Then) |
|---|---------------------------|
| AC-01 | **Given** user di halaman login<br>**When** user klik tombol "Login with Google"<br>**Then** user diarahkan ke Google OAuth consent screen |
| AC-02 | **Given** user sudah authorize di Google<br>**When** user kembali ke aplikasi<br>**Then** user otomatis login dan diarahkan ke upload CV |
| AC-03 | **Given** user sudah pernah login dengan Google<br>**When** user login lagi<br>**Then** user langsung login tanpa consent screen lagi |
| AC-04 | **Given** user cancel OAuth di Google<br>**When** user kembali ke aplikasi<br>**Then** user tetap di halaman login dengan pesan "Login dibatalkan" |

#### Subtasks

| Kode | Task | Assignee | Status |
|------|------|----------|--------|
| ST-US-M1-02-01 | Setup Google Cloud Console project dan OAuth credentials | Backend | ☐ |
| ST-US-M1-02-02 | Implementasi Supabase Auth Google OAuth provider | Backend | ☐ |
| ST-US-M1-02-03 | Implementasi API endpoint POST /api/v1/auth/google dengan OAuth flow | Backend | ☐ |
| ST-US-M1-02-04 | Buat UI tombol "Login with Google" dengan Google branding | Frontend | ☐ |
| ST-US-M1-02-05 | Implementasi OAuth redirect handler dan session creation | Backend | ☐ |
| ST-US-M1-02-06 | Handle error cases (OAuth cancelled, network error) | Full Stack | ☐ |
| ST-US-M1-02-07 | Buat unit tests untuk Google OAuth flow | Backend | ☐ |
| ST-US-M1-02-08 | Buat E2E tests untuk Google login flow | QA | ☐ |

**Definition of Done:**
- [ ] Semua subtasks completed
- [ ] OAuth flow working di staging
- [ ] Error handling complete
- [ ] Code reviewed & approved

---

### US-M1-03: Session Management & Logout

**Sebagai** pengguna yang sudah login,  
**Saya ingin** session saya dikelola dengan aman dan bisa logout,  
**Sehingga** akun saya tetap aman.

**Priority:** 🔴 Must Have  
**Story Points:** 5

#### Acceptance Criteria

| # | Criteria (Given-When-Then) |
|---|---------------------------|
| AC-01 | **Given** user sudah login<br>**When** user refresh halaman<br>**Then** user tetap login (session persisted) |
| AC-02 | **Given** user sudah login<br>**When** user tidak aktif selama 7 hari<br>**Then** session expired dan user harus login ulang |
| AC-03 | **Given** user sudah login<br>**When** user klik tombol Logout<br>**Then** session terminated dan user diarahkan ke halaman login |
| AC-04 | **Given** user sudah logout<br>**When** user mencoba akses halaman protected<br>**Then** user diarahkan ke halaman login |

#### Subtasks

| Kode | Task | Assignee | Status |
|------|------|----------|--------|
| ST-US-M1-03-01 | Implementasi JWT session management dengan expiry 7 hari menggunakan Supabase Auth | Backend | ☐ |
| ST-US-M1-03-02 | Implementasi session refresh mechanism (rolling sessions) | Backend | ☐ |
| ST-US-M1-03-03 | Implementasi API endpoint POST /api/v1/auth/logout | Backend | ☐ |
| ST-US-M1-03-04 | Buat middleware untuk protect authenticated routes (/feed, /saved, /api/v1/*) | Backend | ☐ |
| ST-US-M1-03-05 | Buat UI tombol Logout di header/navigation | Frontend | ☐ |
| ST-US-M1-03-06 | Implementasi session persistence di localStorage/cookies | Frontend | ☐ |
| ST-US-M1-03-07 | Buat auth hook untuk check authentication status | Frontend | ☐ |

**Definition of Done:**
- [ ] Semua subtasks completed
- [ ] Session management tested
- [ ] Security review passed
- [ ] Code reviewed & approved

---

### US-M1-04: Password Reset

**Sebagai** pengguna yang lupa password,  
**Saya ingin** bisa reset password via email,  
**Sehingga** saya bisa mendapatkan kembali akses ke akun saya.

**Priority:** 🔴 Must Have  
**Story Points:** 5

#### Acceptance Criteria

| # | Criteria (Given-When-Then) |
|---|---------------------------|
| AC-01 | **Given** user di halaman login<br>**When** user klik "Lupa Password" dan masukkan email<br>**Then** email reset password terkirim |
| AC-02 | **Given** user menerima email reset<br>**When** user klik link reset dalam 1 jam<br>**Then** user diarahkan ke halaman reset password |
| AC-03 | **Given** user di halaman reset password<br>**When** user masukkan password baru (min 8 chars) dan confirm<br>**Then** password berhasil direset dan user bisa login |
| AC-04 | **Given** user klik link reset setelah 1 jam<br>**When** user akses link<br>**Then** link expired dan user harus request ulang |
| AC-05 | **Given** user request reset dengan email tidak terdaftar<br>**When** user submit<br>**Then** tetap tampilkan pesan "Email terkirim" (security) |

#### Subtasks

| Kode | Task | Assignee | Status |
|------|------|----------|--------|
| ST-US-M1-04-01 | Implementasi API endpoint POST /api/v1/auth/forgot-password | Backend | ☐ |
| ST-US-M1-04-02 | Generate reset token dengan expiry 1 jam | Backend | ☐ |
| ST-US-M1-04-03 | Integrasi Resend email service untuk kirim reset email | Backend | ☐ |
| ST-US-M1-04-04 | Implementasi API endpoint POST /api/v1/auth/reset-password dengan token validation | Backend | ☐ |
| ST-US-M1-04-05 | Buat UI halaman Forgot Password (input email) | Frontend | ☐ |
| ST-US-M1-04-06 | Buat UI halaman Reset Password (input password baru, confirm) | Frontend | ☐ |
| ST-US-M1-04-07 | Buat email template untuk password reset | Frontend | ☐ |
| ST-US-M1-04-08 | Buat unit tests untuk forgot & reset password flow | QA | ☐ |

**Definition of Done:**
- [ ] Semua subtasks completed
- [ ] Email template tested
- [ ] Token expiry working
- [ ] Code reviewed & approved

---

## 4. MODUL 2: CV UPLOAD & AI PROCESSING

**Sprint:** S3-S4  
**Total Story Points:** 47  
**Total Subtasks:** 28

---

### US-M2-01: CV File Upload (PDF/DOCX)

**Sebagai** pencari kerja,  
**Saya ingin** upload CV dalam format PDF atau DOCX,  
**Sehingga** sistem bisa memproses profil saya.

**Priority:** 🔴 Must Have  
**Story Points:** 8

#### Acceptance Criteria

| # | Criteria (Given-When-Then) |
|---|---------------------------|
| AC-01 | **Given** user sudah login<br>**When** user di halaman upload CV<br>**Then** user melihat dropzone untuk upload file |
| AC-02 | **Given** user upload file PDF < 5MB<br>**When** user drop/select file<br>**Then** file ter-upload dan progress bar muncul |
| AC-03 | **Given** user upload file DOCX < 5MB<br>**When** user drop/select file<br>**Then** file ter-upload dan progress bar muncul |
| AC-04 | **Given** user upload file > 5MB<br>**When** user select file<br>**Then** sistem menampilkan error "File maksimal 5MB" |
| AC-05 | **Given** user upload file bukan PDF/DOCX<br>**When** user select file<br>**Then** sistem menampilkan error "Hanya format PDF dan DOCX yang diterima" |
| AC-06 | **Given** file sedang di-upload<br>**When** upload complete<br>**Then** user melihat status "CV berhasil di-upload, sedang diproses..." |

#### Subtasks

| Kode | Task | Assignee | Status |
|------|------|----------|--------|
| ST-US-M2-01-01 | Buat database schema untuk CV table (id, userId, fileUrl, fileName, status, processedAt, createdAt) dengan enum CVStatus (PENDING, PROCESSING, COMPLETED, FAILED) | Backend | ☐ |
| ST-US-M2-01-02 | Setup Supabase Storage bucket untuk CV files dengan RLS policies | Backend | ☐ |
| ST-US-M2-01-03 | Implementasi API endpoint POST /api/v1/cv/upload dengan file validation | Backend | ☐ |
| ST-US-M2-01-04 | Implementasi file type validation (PDF, DOCX) dan size check (max 5MB) | Backend | ☐ |
| ST-US-M2-01-05 | Buat UI dropzone component dengan drag & drop support | Frontend | ☐ |
| ST-US-M2-01-06 | Implementasi file upload dengan progress indicator | Frontend | ☐ |
| ST-US-M2-01-07 | Implementasi client-side file validation sebelum upload | Frontend | ☐ |
| ST-US-M2-01-08 | Buat unit tests untuk file upload endpoint | Backend | ☐ |
| ST-US-M2-01-09 | Buat integration tests untuk upload flow | QA | ☐ |

**Definition of Done:**
- [ ] Semua subtasks completed
- [ ] File upload working dengan progress
- [ ] Validation working (type & size)
- [ ] Code reviewed & approved

---

### US-M2-02: Gemini AI Integration untuk Skills Extraction

**Sebagai** sistem,  
**Saya ingin** mengekstrak hard skills, soft skills, dan tools dari CV menggunakan Gemini AI,  
**Sehingga** bisa mencocokkan dengan lowongan yang relevan.

**Priority:** 🔴 Must Have  
**Story Points:** 13

#### Acceptance Criteria

| # | Criteria (Given-When-Then) |
|---|---------------------------|
| AC-01 | **Given** CV berhasil di-upload<br>**When** CV diproses oleh Gemini AI<br>**Then** hard skills terekstrak dalam format array |
| AC-02 | **Given** CV diproses oleh Gemini AI<br>**When** ekstraksi complete<br>**Then** soft skills terekstrak dalam format array |
| AC-03 | **Given** CV diproses oleh Gemini AI<br>**When** ekstraksi complete<br>**Then** tools/technologies terekstrak dalam format array |
| AC-04 | **Given** CV tidak berisi skills yang jelas<br>**When** AI proses<br>**Then** sistem return empty array dengan warning |
| AC-05 | **Given** Gemini API error/timeout<br>**When** AI proses gagal<br>**Then** sistem retry maksimal 3x dengan exponential backoff |

#### Subtasks

| Kode | Task | Assignee | Status |
|------|------|----------|--------|
| ST-US-M2-02-01 | Setup Google Generative AI SDK dan API key configuration | Backend | ☐ |
| ST-US-M2-02-02 | Buat prompt template untuk skills extraction dari CV | Backend | ☐ |
| ST-US-M2-02-03 | Implementasi background function untuk CV processing dengan Gemini AI | Backend | ☐ |
| ST-US-M2-02-04 | Implementasi retry mechanism dengan exponential backoff (3 retries) | Backend | ☐ |
| ST-US-M2-02-05 | Parse AI response ke structured format (hardSkills[], softSkills[], tools[]) | Backend | ☐ |
| ST-US-M2-02-06 | Simpan hasil ekstraksi ke tabel CVExtract | Backend | ☐ |
| ST-US-M2-02-07 | Implementasi logging untuk AI processing (debug & monitoring) | Backend | ☐ |
| ST-US-M2-02-08 | Buat unit tests untuk AI parsing logic | Backend | ☐ |
| ST-US-M2-02-09 | Test accuracy dengan sample CVs (min 10 CVs) | QA | ☐ |

**Definition of Done:**
- [ ] Semua subtasks completed
- [ ] AI extraction accuracy >70%
- [ ] Retry mechanism working
- [ ] Code reviewed & approved

---

### US-M2-03: Experience Extraction

**Sebagai** sistem,  
**Saya ingin** mengekstrak pengalaman kerja, durasi, dan role dari CV,  
**Sehingga** bisa menentukan seniority level user.

**Priority:** 🔴 Must Have  
**Story Points:** 8

#### Acceptance Criteria

| # | Criteria (Given-When-Then) |
|---|---------------------------|
| AC-01 | **Given** CV diproses oleh Gemini AI<br>**When** ekstraksi complete<br>**Then** list pengalaman kerja terekstrak (company, role, duration) |
| AC-02 | **Given** CV memiliki multiple pengalaman<br>**When** ekstraksi complete<br>**Then** semua pengalaman terekstrak dengan urutan kronologis |
| AC-03 | **Given** CV tidak memiliki pengalaman kerja<br>**When** AI proses<br>**Then** sistem return empty array untuk experience |
| AC-04 | **Given** pengalaman kerja terekstrak<br>**When** data tersimpan<br>**Then** total years of experience bisa dihitung |

#### Subtasks

| Kode | Task | Assignee | Status |
|------|------|----------|--------|
| ST-US-M2-03-01 | Buat prompt template untuk experience extraction dari CV | Backend | ☐ |
| ST-US-M2-03-02 | Integrasikan experience extraction ke CV processing pipeline | Backend | ☐ |
| ST-US-M2-03-03 | Parse AI response ke structured format (company, role, startDate, endDate, duration) | Backend | ☐ |
| ST-US-M2-03-04 | Implementasi logic untuk calculate total years of experience | Backend | ☐ |
| ST-US-M2-03-05 | Simpan experience data ke tabel CVExtract | Backend | ☐ |
| ST-US-M2-03-06 | Buat unit tests untuk experience parsing | Backend | ☐ |
| ST-US-M2-03-07 | Test accuracy dengan sample CVs (min 10 CVs) | QA | ☐ |

**Definition of Done:**
- [ ] Semua subtasks completed
- [ ] Experience extraction accuracy >70%
- [ ] Total experience calculation correct
- [ ] Code reviewed & approved

---

### US-M2-04: Preference Extraction

**Sebagai** sistem,  
**Saya ingin** mengekstrak preferensi (lokasi, job type, salary) dari CV,  
**Sehingga** job matching lebih akurat.

**Priority:** 🔴 Must Have  
**Story Points:** 5

#### Acceptance Criteria

| # | Criteria (Given-When-Then) |
|---|---------------------------|
| AC-01 | **Given** CV diproses oleh Gemini AI<br>**When** ekstraksi complete<br>**Then** lokasi preferensi terekstrak (jika ada) |
| AC-02 | **Given** CV diproses oleh Gemini AI<br>**When** ekstraksi complete<br>**Then** job type preferensi terekstrak (full-time, part-time, contract) |
| AC-03 | **Given** CV mencantumkan salary expectation<br>**When** ekstraksi complete<br>**Then** salary range terekstrak |
| AC-04 | **Given** CV tidak mencantumkan preferensi<br>**When** AI proses<br>**Then** sistem return null untuk field yang tidak ada |

#### Subtasks

| Kode | Task | Assignee | Status |
|------|------|----------|--------|
| ST-US-M2-04-01 | Buat prompt template untuk preference extraction dari CV | Backend | ☐ |
| ST-US-M2-04-02 | Integrasikan preference extraction ke CV processing pipeline | Backend | ☐ |
| ST-US-M2-04-03 | Parse AI response ke structured format (location, jobType, salaryRange) | Backend | ☐ |
| ST-US-M2-04-04 | Simpan preference data ke tabel CVExtract | Backend | ☐ |
| ST-US-M2-04-05 | Buat unit tests untuk preference parsing | Backend | ☐ |

**Definition of Done:**
- [ ] Semua subtasks completed
- [ ] Preference extraction working
- [ ] Code reviewed & approved

---

### US-M2-05: CV Processing Result Display

**Sebagai** pengguna,  
**Saya ingin** melihat hasil ekstraksi CV saya,  
**Sehingga** saya bisa konfirmasi akurasi data.

**Priority:** 🟡 Should Have  
**Story Points:** 5

#### Acceptance Criteria

| # | Criteria (Given-When-Then) |
|---|---------------------------|
| AC-01 | **Given** CV selesai diproses<br>**When** user akses halaman CV<br>**Then** user melihat status "Processing Complete" |
| AC-02 | **Given** CV selesai diproses<br>**When** user lihat hasil<br>**Then** user melihat list skills yang terekstrak |
| AC-03 | **Given** CV selesai diproses<br>**When** user lihat hasil<br>**Then** user melihat list pengalaman kerja yang terekstrak |
| AC-04 | **Given** CV selesai diproses<br>**When** user lihat hasil<br>**Then** user melihat preferensi yang terekstrak |
| AC-05 | **Given** user menemukan data yang salah<br>**When** user edit data<br>**Then** data tersimpan dan digunakan untuk matching |

#### Subtasks

| Kode | Task | Assignee | Status |
|------|------|----------|--------|
| ST-US-M2-05-01 | Implementasi API endpoint GET /api/v1/cv/data untuk fetch extracted data | Backend | ☐ |
| ST-US-M2-05-02 | Buat UI halaman CV Processing Result dengan sections (skills, experience, preferences) | Frontend | ☐ |
| ST-US-M2-05-03 | Buat UI component untuk display skills (tags/chips) | Frontend | ☐ |
| ST-US-M2-05-04 | Buat UI component untuk display experience (timeline cards) | Frontend | ☐ |
| ST-US-M2-05-05 | Implementasi edit functionality untuk setiap field | Frontend | ☐ |
| ST-US-M2-05-06 | Implementasi API endpoint PUT /api/v1/cv/update untuk save edits | Backend | ☐ |

**Definition of Done:**
- [ ] Semua subtasks completed
- [ ] UI displays all extracted data
- [ ] Edit functionality working
- [ ] Code reviewed & approved

---

### US-M2-06: CV Re-upload

**Sebagai** pengguna,  
**Saya ingin** upload CV baru untuk update profil saya,  
**Sehingga** data saya selalu terbaru.

**Priority:** 🔴 Must Have  
**Story Points:** 5

#### Acceptance Criteria

| # | Criteria (Given-When-Then) |
|---|---------------------------|
| AC-01 | **Given** user sudah upload CV<br>**When** user di halaman CV<br>**Then** user melihat tombol "Upload CV Baru" |
| AC-02 | **Given** user upload CV baru<br>**When** user confirm<br>**Then** CV lama diganti dan CV baru diproses |
| AC-03 | **Given** CV baru sedang diproses<br>**When** proses complete<br>**Then** data ekstraksi lama di-replace dengan yang baru |
| AC-04 | **Given** user upload CV baru<br>**When** upload success<br>**Then** user melihat notifikasi "CV berhasil di-update" |

#### Subtasks

| Kode | Task | Assignee | Status |
|------|------|----------|--------|
| ST-US-M2-06-01 | Implementasi logic untuk handle CV re-upload (delete old, create new) | Backend | ☐ |
| ST-US-M2-06-02 | Buat UI tombol "Upload CV Baru" di halaman CV | Frontend | ☐ |
| ST-US-M2-06-03 | Implementasi confirmation dialog sebelum re-upload | Frontend | ☐ |
| ST-US-M2-06-04 | Buat notifikasi success setelah CV di-update | Frontend | ☐ |
| ST-US-M2-06-05 | Buat unit tests untuk re-upload flow | QA | ☐ |

**Definition of Done:**
- [ ] Semua subtasks completed
- [ ] Re-upload replaces old CV
- [ ] Old extracted data cleared
- [ ] Code reviewed & approved

---

### US-M2-07: AI Job Query Parameter Generation

**Sebagai** sistem,
**Saya ingin** generate parameter API TheirStack dari data CV yang terstruktur,
**Sehingga** bisa query lowongan yang relevan dari TheirStack Jobs API.

**Priority:** 🔴 Must Have
**Story Points:** 8

#### Acceptance Criteria

| # | Criteria (Given-When-Then) |
|---|---------------------------|
| AC-01 | **Given** CV telah diproses dan data terstruktur<br>**When** AI Job Query Generator dijalankan<br>**Then** parameter API TheirStack yang valid dihasilkan |
| AC-02 | **Given** AI Job Query Generator berjalan<br>**When** parameter dihasilkan<br>**Then** parameter mencakup: job_title, skills, location, seniority, employment_type |
| AC-03 | **Given** parameter API telah dihasilkan<br>**When** parameter divalidasi<br>**Then** parameter sesuai dengan TheirStack API schema |
| AC-04 | **Given** AI Job Query Generator gagal<br>**When** error terjadi<br>**Then** sistem retry maksimal 3x dengan exponential backoff |
| AC-05 | **Given** semua retry gagal<br>**When** fallback diaktifkan<br>**Then** sistem menggunakan parameter default untuk query |

#### Subtasks

| Kode | Task | Assignee | Status |
|------|------|----------|--------|
| ST-US-M2-07-01 | Buat prompt template untuk Gemini AI untuk generate TheirStack query parameters | Backend | ☐ |
| ST-US-M2-07-02 | Implementasi AI Job Query Generator service | Backend | ☐ |
| ST-US-M2-07-03 | Buat Zod schema untuk TheirStack API query validation | Backend | ☐ |
| ST-US-M2-07-04 | Implementasi retry mechanism dengan exponential backoff (3 retries) | Backend | ☐ |
| ST-US-M2-07-05 | Implementasi fallback parameter mapping (manual mapping) | Backend | ☐ |
| ST-US-M2-07-06 | Integrasikan AI Job Query Generator ke CV processing pipeline | Backend | ☐ |
| ST-US-M2-07-07 | Buat unit tests untuk AI Job Query Generator | Backend | ☐ |
| ST-US-M2-07-08 | Test parameter accuracy dengan sample CVs (min 10 CVs) | QA | ☐ |

**Definition of Done:**
- [ ] Semua subtasks completed
- [ ] AI generates valid TheirStack parameters
- [ ] Retry mechanism working
- [ ] Fallback working
- [ ] Code reviewed & approved

---

## 5. MODUL 3: JOB FEED (SWIPE)

**Sprint:** S5-S6
**Total Story Points:** 73
**Total Subtasks:** 46

---

### US-M3-01: Swipe Right (Apply)

**Sebagai** pencari kerja,  
**Saya ingin** swipe kanan untuk apply job,  
**Sehingga** saya bisa langsung melamar tanpa form panjang.

**Priority:** 🔴 Must Have  
**Story Points:** 13

#### Acceptance Criteria

| # | Criteria (Given-When-Then) |
|---|---------------------------|
| AC-01 | **Given** user melihat job card<br>**When** user swipe right<br>**Then** aplikasi terkirim dengan CV user |
| AC-02 | **Given** user swipe right<br>**When** aplikasi terkirim<br>**Then** user melihat konfirmasi "Lamaran terkirim!" |
| AC-03 | **Given** user swipe right<br>**When** aplikasi gagal terkirim<br>**Then** user melihat error dan job tetap di feed |
| AC-04 | **Given** user sudah apply job<br>**When** user lihat job lagi<br>**Then** job ditandai sebagai "Applied" |
| AC-05 | **Given** user swipe right<br>**When** swipe complete<br>**Then** next job muncul di feed |

#### Subtasks

| Kode | Task | Assignee | Status |
|------|------|----------|--------|
| ST-US-M3-01-01 | Buat database schema untuk Application table (id, userId, jobId, cvId, status, appliedAt, updatedAt) dengan enum ApplicationStatus (SUBMITTED, VIEWED, INTERVIEW, OFFER, REJECTED, WITHDRAWN) dan unique index [userId, jobId] | Backend | ☐ |
| ST-US-M3-01-02 | Implementasi API endpoint POST /api/v1/jobs/apply/{jobId} | Backend | ☐ |
| ST-US-M3-01-03 | Implementasi swipe gesture detection dengan Framer Motion | Frontend | ☐ |
| ST-US-M3-01-04 | Buat animasi swipe right (visual feedback) | Frontend | ☐ |
| ST-US-M3-01-05 | Implementasi optimistic UI update untuk swipe right | Frontend | ☐ |
| ST-US-M3-01-06 | Buat UI konfirmasi "Lamaran terkirim!" dengan animation | Frontend | ☐ |
| ST-US-M3-01-07 | Handle error cases (network error, API error) | Full Stack | ☐ |
| ST-US-M3-01-08 | Implementasi auto-fetch next job setelah swipe | Frontend | ☐ |
| ST-US-M3-01-09 | Buat unit tests untuk apply endpoint | Backend | ☐ |
| ST-US-M3-01-10 | Buat E2E tests untuk swipe right flow | QA | ☐ |

**Definition of Done:**
- [ ] Semua subtasks completed
- [ ] Swipe gesture smooth (<100ms response)
- [ ] Application submitted successfully
- [ ] Code reviewed & approved

---

### US-M3-02: Swipe Left (Skip)

**Sebagai** pencari kerja,  
**Saya ingin** swipe kiri untuk skip job,  
**Sehingga** saya bisa lanjut ke job berikutnya.

**Priority:** 🔴 Must Have  
**Story Points:** 8

#### Acceptance Criteria

| # | Criteria (Given-When-Then) |
|---|---------------------------|
| AC-01 | **Given** user melihat job card<br>**When** user swipe left<br>**Then** job di-skip dan next job muncul |
| AC-02 | **Given** user swipe left<br>**When** swipe complete<br>**Then** job ditandai sebagai "Skipped" di database |
| AC-03 | **Given** user swipe left<br>**When** animasi complete<br>**Then** job card hilang dari feed |
| AC-04 | **Given** user sudah skip job<br>**When** user refresh feed<br>**Then** job yang di-skip tidak muncul lagi |

#### Subtasks

| Kode | Task | Assignee | Status |
|------|------|----------|--------|
| ST-US-M3-02-01 | Implementasi swipe left gesture detection | Frontend | ☐ |
| ST-US-M3-02-02 | Buat animasi swipe left (visual feedback) | Frontend | ☐ |
| ST-US-M3-02-03 | Implementasi API endpoint POST /api/v1/jobs/swipe dengan direction: left | Backend | ☐ |
| ST-US-M3-04-04 | Simpan swipe history ke database (jobId, userId, direction, timestamp) | Backend | ☐ |
| ST-US-M3-02-05 | Implementasi optimistic UI update untuk swipe left | Frontend | ☐ |
| ST-US-M3-02-06 | Filter out skipped jobs dari feed query | Backend | ☐ |
| ST-US-M3-02-07 | Buat unit tests untuk swipe left endpoint | Backend | ☐ |
| ST-US-M3-02-08 | Buat E2E tests untuk swipe left flow | QA | ☐ |

**Definition of Done:**
- [ ] Semua subtasks completed
- [ ] Swipe gesture smooth
- [ ] Skip history saved
- [ ] Code reviewed & approved

---

### US-M3-03: Save Job Button

**Sebagai** pencari kerja,  
**Saya ingin** save job untuk nanti,  
**Sehingga** job tidak hilang dan bisa saya review lagi.

**Priority:** 🔴 Must Have  
**Story Points:** 5

#### Acceptance Criteria

| # | Criteria (Given-When-Then) |
|---|---------------------------|
| AC-01 | **Given** user melihat job card<br>**When** user tap tombol Save<br>**Then** job masuk ke saved jobs list |
| AC-02 | **Given** user sudah save job<br>**When** user lihat job lagi<br>**Then** tombol Save berubah jadi "Saved" dengan icon berbeda |
| AC-03 | **Given** user sudah save job<br>**When** user tap tombol Saved<br>**Then** job di-remove dari saved jobs |
| AC-04 | **Given** user save job<br>**When** save success<br>**Then** user melihat toast notification "Job disimpan" |

#### Subtasks

| Kode | Task | Assignee | Status |
|------|------|----------|--------|
| ST-US-M3-03-01 | Buat database schema untuk SavedJob table (id, userId, jobId, savedAt) | Backend | ☐ |
| ST-US-M3-03-02 | Implementasi API endpoint POST /api/v1/jobs/save/{jobId} | Backend | ☐ |
| ST-US-M3-03-03 | Implementasi API endpoint DELETE /api/v1/jobs/unsave/{jobId} | Backend | ☐ |
| ST-US-M3-03-04 | Buat UI tombol Save dengan icon (bookmark) | Frontend | ☐ |
| ST-US-M3-03-05 | Implementasi toggle Save/Unsave functionality | Frontend | ☐ |
| ST-US-M3-03-06 | Buat toast notification untuk save/unsave | Frontend | ☐ |
| ST-US-M3-03-07 | Buat unit tests untuk save/unsave endpoints | Backend | ☐ |

**Definition of Done:**
- [ ] Semua subtasks completed
- [ ] Save/Unsave working
- [ ] UI state updates correctly
- [ ] Code reviewed & approved

---

### US-M3-04: Job Card Display

**Sebagai** pencari kerja,  
**Saya ingin** melihat info job penting di card,  
**Sehingga** saya bisa putuskan cepat untuk apply atau skip.

**Priority:** 🔴 Must Have  
**Story Points:** 8

#### Acceptance Criteria

| # | Criteria (Given-When-Then) |
|---|---------------------------|
| AC-01 | **Given** user melihat job card<br>**When** card rendered<br>**Then** job title dan company ditampilkan |
| AC-02 | **Given** user melihat job card<br>**When** card rendered<br>**Then** lokasi job ditampilkan |
| AC-03 | **Given** user melihat job card<br>**When** card rendered<br>**Then** job type (full-time, contract) ditampilkan |
| AC-04 | **Given** user melihat job card<br>**When** card rendered<br>**Then** salary range ditampilkan (jika ada) |
| AC-05 | **Given** user melihat job card<br>**When** card rendered<br>**Then** top 3-5 skills yang match ditampilkan |
| AC-06 | **Given** user melihat job card<br>**When** card rendered<br>**Then** waktu posting ditampilkan (e.g., "2 hari yang lalu") |

#### Subtasks

| Kode | Task | Assignee | Status |
|------|------|----------|--------|
| ST-US-M3-04-01 | Buat komponen JobCard dengan layout yang clean | Frontend | ☐ |
| ST-US-M3-04-02 | Implementasi display untuk job title, company, location | Frontend | ☐ |
| ST-US-M3-04-03 | Implementasi display untuk job type dengan badge | Frontend | ☐ |
| ST-US-M3-04-04 | Implementasi display untuk salary range (formatted) | Frontend | ☐ |
| ST-US-M3-04-05 | Implementasi display untuk matched skills (tags) | Frontend | ☐ |
| ST-US-M3-04-06 | Implementasi relative time formatting (e.g., "2 hari yang lalu") | Frontend | ☐ |
| ST-US-M3-04-07 | Styling card dengan Tailwind CSS (responsive) | Frontend | ☐ |
| ST-US-M3-04-08 | Test card di berbagai screen sizes (mobile, tablet, desktop) | Frontend | ☐ |

**Definition of Done:**
- [ ] Semua subtasks completed
- [ ] Card displays all required info
- [ ] Responsive di semua devices
- [ ] Code reviewed & approved

---

### US-M3-05: Job Detail View

**Sebagai** pencari kerja,  
**Saya ingin** lihat detail job lengkap,  
**Sehingga** saya bisa evaluasi sebelum apply.

**Priority:** 🔴 Must Have  
**Story Points:** 5

#### Acceptance Criteria

| # | Criteria (Given-When-Then) |
|---|---------------------------|
| AC-01 | **Given** user melihat job card<br>**When** user tap card<br>**Then** modal/popup detail job terbuka |
| AC-02 | **Given** user di detail job<br>**When** modal terbuka<br>**Then** full job description ditampilkan |
| AC-03 | **Given** user di detail job<br>**When** modal terbuka<br>**Then** requirements/qualifications ditampilkan |
| AC-04 | **Given** user di detail job<br>**When** modal terbuka<br>**Then** benefits ditampilkan (jika ada) |
| AC-05 | **Given** user di detail job<br>**When** user tap tombol Apply<br>**Then** job di-apply dan modal tertutup |
| AC-06 | **Given** user di detail job<br>**When** user tap close button<br>**Then** modal tertutup dan user kembali ke feed |

#### Subtasks

| Kode | Task | Assignee | Status |
|------|------|----------|--------|
| ST-US-M3-05-01 | Implementasi API endpoint GET /api/v1/jobs/detail/{jobId} | Backend | ☐ |
| ST-US-M3-05-02 | Buat UI modal/popup untuk job detail | Frontend | ☐ |
| ST-US-M3-05-03 | Implementasi display untuk full job description | Frontend | ☐ |
| ST-US-M3-05-04 | Implementasi display untuk requirements & benefits | Frontend | ☐ |
| ST-US-M3-05-05 | Buat tombol Apply di dalam modal | Frontend | ☐ |
| ST-US-M3-05-06 | Implementasi close modal functionality (X button, click outside, ESC) | Frontend | ☐ |
| ST-US-M3-05-07 | Handle loading state saat fetch job detail | Frontend | ☐ |

**Definition of Done:**
- [ ] Semua subtasks completed
- [ ] Modal opens/closes correctly
- [ ] All detail info displayed
- [ ] Code reviewed & approved

---

### US-M3-06: Application Confirmation & Notification

**Sebagai** pencari kerja,  
**Saya ingin** dapat konfirmasi setelah apply,  
**Sehingga** saya tahu status lamaran saya.

**Priority:** 🔴 Must Have  
**Story Points:** 8

#### Acceptance Criteria

| # | Criteria (Given-When-Then) |
|---|---------------------------|
| AC-01 | **Given** user swipe right (apply)<br>**When** aplikasi terkirim<br>**Then** user melihat konfirmasi "Lamaran terkirim!" |
| AC-02 | **Given** user apply job<br>**When** aplikasi terkirim<br>**Then** user menerima email konfirmasi |
| AC-03 | **Given** user sudah apply<br>**When** user cek aplikasi<br>**Then** status aplikasi adalah "Submitted" |
| AC-04 | **Given** user apply job<br>**When** email terkirim<br>**Then** email berisi detail job dan timestamp aplikasi |

#### Subtasks

| Kode | Task | Assignee | Status |
|------|------|----------|--------|
| ST-US-M3-06-01 | Implementasi email template untuk application confirmation | Backend | ☐ |
| ST-US-M3-06-02 | Integrasikan Resend email service untuk kirim konfirmasi | Backend | ☐ |
| ST-US-M3-06-03 | Buat UI komponen confirmation toast/modal setelah apply | Frontend | ☐ |
| ST-US-M3-06-04 | Implementasi tracking untuk email sent status | Backend | ☐ |
| ST-US-M3-06-05 | Buat unit tests untuk email notification | Backend | ☐ |
| ST-US-M3-06-06 | Test email delivery di berbagai email providers | QA | ☐ |

**Definition of Done:**
- [ ] Semua subtasks completed
- [ ] Email sent successfully
- [ ] UI confirmation displayed
- [ ] Code reviewed & approved

---

### US-M3-07: Undo Swipe (Optional)

**Sebagai** pencari kerja,  
**Saya ingin** undo swipe terakhir,  
**Sehingga** saya bisa koreksi jika salah swipe.

**Priority:** 🟡 Should Have  
**Story Points:** 5

#### Acceptance Criteria

| # | Criteria (Given-When-Then) |
|---|---------------------------|
| AC-01 | **Given** user baru saja swipe<br>**When** user tap tombol Undo dalam 5 detik<br>**Then** swipe terakhir di-reverse |
| AC-02 | **Given** user swipe right<br>**When** user undo<br>**Then** aplikasi dibatalkan dan job kembali ke feed |
| AC-03 | **Given** user swipe left<br>**When** user undo<br>**Then** skip dibatalkan dan job kembali ke feed |
| AC-04 | **Given** user swipe lebih dari 5 detik lalu<br>**When** user tap Undo<br>**Then** tombol Undo disabled |

#### Subtasks

| Kode | Task | Assignee | Status |
|------|------|----------|--------|
| ST-US-M3-07-01 | Implementasi swipe history tracking (last 5 swipes) | Backend | ☐ |
| ST-US-M3-07-02 | Implementasi API endpoint POST /api/v1/jobs/undo-swipe | Backend | ☐ |
| ST-US-M3-07-03 | Buat UI tombol Undo dengan timer 5 detik | Frontend | ☐ |
| ST-US-M3-07-04 | Implementasi logic untuk reverse swipe (delete application/unskip) | Backend | ☐ |
| ST-US-M3-07-05 | Buat unit tests untuk undo swipe flow | QA | ☐ |

**Definition of Done:**
- [ ] Semua subtasks completed
- [ ] Undo working within 5 seconds
- [ ] Swipe reversed correctly
- [ ] Code reviewed & approved

---

### US-M3-08: Share Job

**Sebagai** pencari kerja,  
**Saya ingin** share job ke teman,  
**Sehingga** saya bisa rekomendasikan job yang menarik.

**Priority:** 🔴 Must Have  
**Story Points:** 5

#### Acceptance Criteria

| # | Criteria (Given-When-Then) |
|---|---------------------------|
| AC-01 | **Given** user melihat job card<br>**When** user tap tombol Share<br>**Then** share dialog terbuka |
| AC-02 | **Given** user di share dialog<br>**When** user pilih platform (WhatsApp, Twitter, dll)<br>**Then** job bisa di-share dengan link |
| AC-03 | **Given** user share job<br>**When** link dibuka<br>**Then** job detail page terbuka (public view) |
| AC-04 | **Given** user share job<br>**When** share success<br>**Then** user melihat konfirmasi "Job berhasil di-share" |

#### Subtasks

| Kode | Task | Assignee | Status |
|------|------|----------|--------|
| ST-US-M3-08-01 | Implementasi Web Share API untuk native sharing | Frontend | ☐ |
| ST-US-M3-08-02 | Buat UI tombol Share dengan icon | Frontend | ☐ |
| ST-US-M3-08-03 | Buat public job detail page (non-authenticated) | Frontend | ☐ |
| ST-US-M3-08-04 | Generate unique shareable link untuk setiap job | Backend | ☐ |
| ST-US-M3-08-05 | Implementasi fallback share dialog (jika Web Share API tidak support) | Frontend | ☐ |
| ST-US-M3-08-06 | Buat unit tests untuk share functionality | QA | ☐ |

**Definition of Done:**
- [ ] Semua subtasks completed
- [ ] Share dialog working
- [ ] Public job page accessible
- [ ] Code reviewed & approved

---

### US-M3-09: Job Ranking Engine

**Sebagai** pencari kerja,
**Saya ingin** melihat job yang paling relevan di awal feed,
**Sehingga** saya tidak perlu swipe terlalu banyak untuk menemukan job yang cocok.

**Priority:** 🔴 Must Have
**Story Points:** 8

#### Acceptance Criteria

| # | Criteria (Given-When-Then) |
|---|---------------------------|
| AC-01 | **Given** jobs telah diambil dari TheirStack API<br>**When** Job Ranking Engine dijalankan<br>**Then** semua jobs diberi relevance score (0-100%) |
| AC-02 | **Given** jobs telah di-rank<br>**When** feed ditampilkan<br>**Then** jobs diurutkan dari relevance score tertinggi ke terendah |
| AC-03 | **Given** candidate dengan skills React, TypeScript<br>**When** job membutuhkan React, TypeScript, CSS<br>**Then** skills similarity score = 67% (2/3 matched) |
| AC-04 | **Given** candidate junior developer<br>**When** job untuk junior position<br>**Then** experience level match score = 100% |
| AC-05 | **Given** candidate prefer remote<br>**When** job adalah remote<br>**Then** location match score = 100% |

#### Subtasks

| Kode | Task | Assignee | Status |
|------|------|----------|--------|
| ST-US-M3-09-01 | Buat database schema untuk Job table dengan relevanceScore field | Backend | ☐ |
| ST-US-M3-09-02 | Implementasi calculateSkillsSimilarity function | Backend | ☐ |
| ST-US-M3-09-03 | Implementasi calculateTitleSimilarity function (semantic matching) | Backend | ☐ |
| ST-US-M3-09-04 | Implementasi calculateExperienceMatch function | Backend | ☐ |
| ST-US-M3-09-05 | Implementasi calculateLocationMatch function | Backend | ☐ |
| ST-US-M3-09-06 | Implementasi main calculateMatchScore function dengan weighted formula | Backend | ☐ |
| ST-US-M3-09-07 | Integrasikan Job Ranking Engine ke job feed query | Backend | ☐ |
| ST-US-M3-09-08 | Update job feed API untuk return jobs sorted by relevanceScore | Backend | ☐ |
| ST-US-M3-09-09 | Buat unit tests untuk ranking engine functions | Backend | ☐ |
| ST-US-M3-09-10 | Test ranking accuracy dengan sample data (min 20 jobs) | QA | ☐ |

**Definition of Done:**
- [ ] Semua subtasks completed
- [ ] Ranking engine calculates scores correctly
- [ ] Feed sorted by relevance
- [ ] Code reviewed & approved

---

## 6. MODUL 4: SAVED JOBS

**Sprint:** S7-S8  
**Total Story Points:** 39  
**Total Subtasks:** 18

---

### US-M4-01: Saved Jobs List

**Sebagai** pencari kerja,  
**Saya ingin** lihat list saved jobs,  
**Sehingga** saya bisa review nanti.

**Priority:** 🔴 Must Have  
**Story Points:** 5

#### Acceptance Criteria

| # | Criteria (Given-When-Then) |
|---|---------------------------|
| AC-01 | **Given** user sudah save beberapa jobs<br>**When** user navigate ke halaman Saved Jobs<br>**Then** semua saved jobs ditampilkan |
| AC-02 | **Given** user di halaman Saved Jobs<br>**When** halaman loaded<br>**Then** job ditampilkan dengan info yang sama seperti di feed |
| AC-03 | **Given** user belum save jobs<br>**When** user navigate ke Saved Jobs<br>**Then** user melihat pesan "Belum ada job yang disimpan" |
| AC-04 | **Given** user punya saved jobs<br>**When** user refresh halaman<br>**Then** saved jobs tetap ada |

#### Subtasks

| Kode | Task | Assignee | Status |
|------|------|----------|--------|
| ST-US-M4-01-01 | Buat database schema untuk SavedJob table (id, userId, jobId, notes, savedAt) dengan unique index [userId, jobId] dan index pada userId dan jobId | Backend | ☐ |
| ST-US-M4-01-02 | Implementasi API endpoint GET /api/v1/jobs/saved | Backend | ☐ |
| ST-US-M4-01-03 | Buat UI halaman Saved Jobs dengan list layout | Frontend | ☐ |
| ST-US-M4-01-04 | Buat empty state component untuk "Belum ada job yang disimpan" | Frontend | ☐ |
| ST-US-M4-01-05 | Implementasi pagination/infinite scroll untuk saved jobs | Frontend | ☐ |
| ST-US-M4-01-06 | Buat navigation link ke Saved Jobs di header/menu | Frontend | ☐ |

**Definition of Done:**
- [ ] Semua subtasks completed
- [ ] Saved jobs list displayed
- [ ] Empty state working
- [ ] Code reviewed & approved

---

### US-M4-02: Apply from Saved

**Sebagai** pencari kerja,  
**Saya ingin** apply langsung dari saved jobs,  
**Sehingga** saya bisa lamar setelah review.

**Priority:** 🔴 Must Have  
**Story Points:** 5

#### Acceptance Criteria

| # | Criteria (Given-When-Then) |
|---|---------------------------|
| AC-01 | **Given** user di halaman Saved Jobs<br>**When** user tap tombol Apply<br>**Then** aplikasi terkirim dengan CV user |
| AC-02 | **Given** user apply dari saved jobs<br>**When** aplikasi terkirim<br>**Then** user melihat konfirmasi "Lamaran terkirim!" |
| AC-03 | **Given** user sudah apply job<br>**When** user refresh saved jobs<br>**Then** job ditandai sebagai "Applied" |
| AC-04 | **Given** user apply dari saved jobs<br>**When** aplikasi gagal<br>**Then** user melihat error dan job tetap di saved list |

#### Subtasks

| Kode | Task | Assignee | Status |
|------|------|----------|--------|
| ST-US-M4-02-01 | Integrasikan apply button di saved jobs list dengan apply endpoint | Frontend | ☐ |
| ST-US-M4-02-02 | Buat UI tombol Apply di setiap saved job card | Frontend | ☐ |
| ST-US-M4-02-03 | Implementasi confirmation dialog sebelum apply | Frontend | ☐ |
| ST-US-M4-02-04 | Update job status di saved list setelah apply | Frontend | ☐ |
| ST-US-M4-02-05 | Buat unit tests untuk apply from saved flow | QA | ☐ |

**Definition of Done:**
- [ ] Semua subtasks completed
- [ ] Apply from saved working
- [ ] Status updates correctly
- [ ] Code reviewed & approved

---

### US-M4-03: Remove from Saved

**Sebagai** pencari kerja,  
**Saya ingin** remove job dari saved list,  
**Sehingga** list saya tetap relevan.

**Priority:** 🔴 Must Have  
**Story Points:** 3

#### Acceptance Criteria

| # | Criteria (Given-When-Then) |
|---|---------------------------|
| AC-01 | **Given** user di halaman Saved Jobs<br>**When** user tap tombol Remove<br>**Then** job dihapus dari saved list |
| AC-02 | **Given** user remove job<br>**When** remove success<br>**Then** user melihat toast "Job dihapus dari saved" |
| AC-03 | **Given** user remove job<br>**When** user refresh halaman<br>**Then** job tidak muncul lagi di saved list |
| AC-04 | **Given** user remove job<br>**When** job dihapus<br>**Then** job bisa muncul lagi di feed |

#### Subtasks

| Kode | Task | Assignee | Status |
|------|------|----------|--------|
| ST-US-M4-03-01 | Buat UI tombol Remove (trash icon) di saved job card | Frontend | ☐ |
| ST-US-M4-03-02 | Implementasi confirmation dialog sebelum remove | Frontend | ☐ |
| ST-US-M4-03-03 | Implementasi optimistic UI update setelah remove | Frontend | ☐ |
| ST-US-M4-03-04 | Buat toast notification untuk remove action | Frontend | ☐ |
| ST-US-M4-03-05 | Buat unit tests untuk remove from saved | QA | ☐ |

**Definition of Done:**
- [ ] Semua subtasks completed
- [ ] Remove working
- [ ] UI updates correctly
- [ ] Code reviewed & approved

---

### US-M4-04: Export Saved Jobs

**Sebagai** pencari kerja,  
**Saya ingin** export saved jobs ke CSV/PDF,  
**Sehingga** saya bisa review offline.

**Priority:** 🟡 Should Have  
**Story Points:** 5

#### Acceptance Criteria

| # | Criteria (Given-When-Then) |
|---|---------------------------|
| AC-01 | **Given** user di halaman Saved Jobs<br>**When** user tap tombol Export<br>**Then** download dimulai |
| AC-02 | **Given** user export ke CSV<br>**When** file downloaded<br>**Then** file berisi list saved jobs dengan kolom: title, company, location, salary, savedAt |
| AC-03 | **Given** user export ke PDF<br>**When** file downloaded<br>**Then** PDF berisi list saved jobs dengan format yang rapi |
| AC-04 | **Given** user belum save jobs<br>**When** user tap Export<br>**Then** tombol Export disabled |

#### Subtasks

| Kode | Task | Assignee | Status |
|------|------|----------|--------|
| ST-US-M4-04-01 | Implementasi API endpoint GET /api/v1/jobs/saved/export?format=csv|pdf | Backend | ☐ |
| ST-US-M4-04-02 | Implementasi CSV generation dengan header dan data | Backend | ☐ |
| ST-US-M4-04-03 | Implementasi PDF generation dengan formatting yang rapi | Backend | ☐ |
| ST-US-M4-04-04 | Buat UI tombol Export dengan dropdown CSV/PDF | Frontend | ☐ |
| ST-US-M4-04-05 | Implementasi file download di frontend | Frontend | ☐ |
| ST-US-M4-04-06 | Disable Export button jika tidak ada saved jobs | Frontend | ☐ |

**Definition of Done:**
- [ ] Semua subtasks completed
- [ ] CSV export working
- [ ] PDF export working
- [ ] Code reviewed & approved

---

## 7. SUMMARY

### 7.1 Summary

| Modul | User Stories | Subtasks | Story Points |
|-------|--------------|----------|--------------|
| M1: User Authentication | 4 | 16 | 31 |
| M2: CV Upload & AI Processing | 7 | 36 | 55 |
| M3: Job Feed (Swipe) | 9 | 46 | 73 |
| M4: Saved Jobs | 4 | 19 | 39 |
| **Total** | **24** | **117** | **198** |

### Priority Breakdown

| Priority | Count | Percentage |
|----------|-------|------------|
| 🔴 Must Have | 20 | 83% |
| 🟡 Should Have | 4 | 17% |
| 🟢 Nice to Have | 0 | 0% |

### Sprint Allocation

| Sprint | Modul | User Stories | Story Points | Subtasks |
|--------|-------|--------------|--------------|----------|
| S1-S2 | M1 | 4 | 31 | 16 |
| S3-S4 | M2 | 7 | 55 | 36 |
| S5-S6 | M3 | 9 | 73 | 46 |
| S7-S8 | M4 | 4 | 39 | 19 |

---

## APPENDIX

### A. Story Points Reference

| Points | Effort | Contoh |
|--------|--------|--------|
| 1 | Trivial | Fix typo, small CSS change |
| 2 | Small | Simple bug fix, minor feature |
| 3 | Medium | Feature dengan sedikit complexity |
| 5 | Medium-High | Feature dengan multiple components |
| 8 | High | Feature kompleks dengan integration |
| 13 | Very High | Epic feature, multiple integrations |

### B. Definition of Ready (Sebelum Sprint)

- [ ] User story jelas dan lengkap
- [ ] Acceptance criteria defined
- [ ] Dependencies identified
- [ ] Estimasi story points done
- [ ] UI/UX design ready (jika applicable)
- [ ] API contract defined (jika applicable)

### C. Definition of Done (Setiap Story)

- [ ] Code complete
- [ ] Unit tests written (>80% coverage)
- [ ] Integration/E2E tests pass
- [ ] Code reviewed & approved
- [ ] Documentation updated
- [ ] No critical/major bugs
- [ ] Deployed to staging

### D. Alignment dengan ITA (Implementation & Technical Architecture)

Dokumen User Stories ini selaras dengan dokumen ITA (DOC-HM-ITA-001) dalam hal:

#### D.1 API Endpoint Pattern

Semua endpoint mengikuti pattern: `/api/v1/{resource}/{method}`

| Modul | Endpoints | Referensi ITA |
|-------|-----------|---------------|
| Auth | POST /api/v1/auth/register, /login, /logout, /forgot-password | Section 2.2 |
| CV | POST /api/v1/cv/upload, /process, GET /api/v1/cv/data, PUT /api/v1/cv/update | Section 2.2 |
| Jobs | GET /api/v1/jobs/feed, /detail/{id}, POST /api/v1/jobs/swipe, /apply/{id}, /save/{id}, DELETE /api/v1/jobs/unsave/{id} | Section 2.2 |
| Saved | GET /api/v1/jobs/saved | Section 2.2 |

#### D.2 Database Schema

| Entity | Fields | Referensi ITA |
|--------|--------|---------------|
| User | id, email, passwordHash, createdAt, updatedAt (index: email) | Section 6.1 |
| CV | id, userId, fileUrl, fileName, status (enum: PENDING, PROCESSING, COMPLETED, FAILED), processedAt, createdAt | Section 6.1 |
| Job | id, externalId, source, title, company, location, description, skills[], seniority, jobType, salaryRange, postedAt, relevanceScore | Section 6.1 |
| Application | id, userId, jobId, cvId, status (enum: SUBMITTED, VIEWED, INTERVIEW, OFFER, REJECTED, WITHDRAWN), appliedAt, updatedAt | Section 6.1 |
| SavedJob | id, userId, jobId, notes, savedAt (unique: userId+jobId) | Section 6.1 |

#### D.3 Technology Stack

| Layer | Technology | Versi | Referensi ITA |
|-------|------------|-------|---------------|
| Framework | Next.js | 16.x | Section 3.1 |
| UI Library | React | 19.0.x | Section 3.1 |
| Language | TypeScript | 5.7.x | Section 3.1 |
| Styling | Tailwind CSS | 4.0.x | Section 3.1 |
| Icons | React Icons | 5.4.x | Section 3.1 |
| Animations | Framer Motion | 11.11.x | Section 3.1 |
| Data Fetching | TanStack Query | 5.62.x | Section 3.1 |
| Validation | Zod | 4.x | Section 3.1 |
| ORM | Prisma | 7.x | Section 3.2 |
| Auth | Supabase Auth | 2.x | Section 3.2 |
| Storage | Supabase Storage | 2.x | Section 3.3 |
| Email | Resend | 4.0.x | Section 3.2 |
| AI | Google Generative AI | 0.21.x | Section 3.2 |

#### D.4 Security

- Middleware authentication untuk protected routes: `/feed`, `/saved`, `/api/v1/*`
- JWT session management dengan expiry 7 hari
- Input validation menggunakan Zod 4
- RLS (Row Level Security) policies di Supabase Storage

---

*Dokumen ini adalah bagian dari Project Documentation HappyMonday*  
*Lokasi: `/docs/projects/01-05-USER-STORIES-HAPPY-MONDAY.md`*  
*© 2026 HappyMonday Project Team*
