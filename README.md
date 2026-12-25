<div align="center">
  <img src="./assets/banner.svg" alt="Muhidin Nasir — Senior Mobile Application Engineer" width="100%" />

  <br /><br />

  <a href="https://muhidin-portfolio.vercel.app">
    <img src="https://img.shields.io/badge/Portfolio-muhidin--portfolio.vercel.app-c43c17?style=flat-square&logo=vercel&logoColor=white" alt="Portfolio" />
  </a>
  <a href="https://muhidin-portfolio.vercel.app/resume">
    <img src="https://img.shields.io/badge/Resume-View%20Online-17181c?style=flat-square&logo=readthedocs&logoColor=white" alt="Resume" />
  </a>
  <a href="https://www.linkedin.com/in/muhidin-nasir-796a72226">
    <img src="https://img.shields.io/badge/LinkedIn-Muhidin%20Nasir-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn" />
  </a>
  <a href="mailto:muhidinnasir48@gmail.com">
    <img src="https://img.shields.io/badge/Email-muhidinnasir48%40gmail.com-2D333B?style=flat-square&logo=gmail&logoColor=white" alt="Email" />
  </a>
</div>

---

### About Me

I'm a **Senior Mobile Application Engineer** based in Addis Ababa, Ethiopia (`EAT / UTC+3`) with **5+ years of experience** shipping Flutter apps for Android and iOS across social video, freight and courier logistics, ride-hailing, e-commerce, and live audio streaming.

I care about the details users notice without naming: video playback that recovers instead of stalling, screens that work cleanly with TalkBack and VoiceOver, tests that ship with the code, and releases that go out without drama.

Alongside my production mobile work, I'm actively building public **backend, AI, cloud, and system-design projects** — clearly separated below from my professional employment history so every claim can be verified.

---

### Production Experience & Shipped Mobile Apps

*Most of my professional code lives in private employer and client repositories. Below are the products I've shipped or contributed to, with links to public store listings.*

| Product | Role & Scope | Platform / Stack | Store |
| :--- | :--- | :--- | :--- |
| **Sydro** · *Infra Tech Software Services* | Mobile engineer on a social video platform (`100K+` downloads on Google Play). Focus across playback reliability, live streaming, creator and account features, accessibility and test automation, and releases & monitoring. | Android · iOS<br/>`Flutter` `GetX` `Firebase` `Sentry` | [Play Store](https://play.google.com/store/apps/details?id=technology.infratech.sydro) · [App Store](https://apps.apple.com/app/sydro/id6758503133) |
| **Wanza Express** · *Niyat Consultancy* | Primary developer of a courier operations app: shipment registration, branch transfers, payment/tax recording, and role-based access over Keycloak OIDC. | Android<br/>`Flutter` `Riverpod` `Keycloak` `SignalR` | [Play Store](https://play.google.com/store/apps/details?id=com.courier.wanza) |
| **Trucksload Logistics** · *Niyat Consultancy* | Primary developer of a freight marketplace: live truck tracking over SignalR on Google Maps, load bidding, and Telebirr wallet top-up via native SDK bridge. | Android · iOS<br/>`Flutter` `Riverpod` `SignalR` `Google Maps` | [Play Store](https://play.google.com/store/apps/details?id=com.trucksload.logistics) · [App Store](https://apps.apple.com/app/trucksload-logistics/id6754762121) |
| **Classy Trips** · *Rider & Driver* | Built both apps from the first commit (originally Kegeberew Taxi): dispatch & live tracking over GraphQL subscriptions, driver background service with overlay alerts, Chapa wallet. | Android<br/>`Flutter` `Provider` `GraphQL` `Google Maps` | [Rider](https://play.google.com/store/apps/details?id=com.classyrider.app) · [Driver](https://play.google.com/store/apps/details?id=com.classydriver.app) |
| **Ashewa Seller** · *Ashewa Technology* | Sole developer of the vendor marketplace app: products, pricing, and subscriptions over GraphQL with PDF order export. | Android<br/>`Flutter` `BLoC` `GraphQL` | [Play Store](https://play.google.com/store/apps/details?id=com.ashewasellermobile.app) |

*Additional shipped and client work:* **Axumite** (ride-hailing apps, team lead), **Ashewa Delivery** (v1.0 → v2.4), **FM Addis 97.1** (radio streaming for EBC), **Delalaye** (broker marketplace), **Taxiye** (maintenance across Java, Flutter & Swift apps), and a full-stack client **rewards platform** (`Flutter`, `Kotlin`, `NestJS`, `PostgreSQL`, `Next.js`). Full timeline on [muhidin-portfolio.vercel.app](https://muhidin-portfolio.vercel.app).

---

### Public Repositories & Portfolio Projects

*Independent public repositories demonstrating code structure, testing, and active expansion into full-stack, backend, and cloud engineering.*

| Repository | Type | What It Shows | Stack |
| :--- | :--- | :--- | :--- |
| **[`courierflow-api`](https://github.com/muhidinnasir/courierflow-api)** | Portfolio Project *(Backend / DevOps)* | Clean-room courier & shipment dispatch API: Argon2id + JWT refresh-token rotation with reuse detection, RBAC, explicit state machine, durable `Idempotency-Key` support, append-only audit log, Alembic migrations, Docker Compose, Terraform starter, C4 Mermaid diagrams, ADRs, and PostgreSQL 16 CI. | `Python` `FastAPI` `PostgreSQL` `SQLAlchemy` `Alembic` `Docker` `Pytest` |
| **[`mini_catalog`](https://github.com/muhidinnasir/mini_catalog)** | Public Code Sample *(Mobile)* | Clean Architecture + BLoC product catalog built in one day as a technical assessment: debounced search, category filters, offline cache fallback, 41 passing unit/widget/BLoC tests, and GitHub Actions CI. | `Flutter` `Dart` `BLoC` `Dio` `get_it` `mocktail` |

---

### Technical Expertise

| Track | Technologies |
| :--- | :--- |
| **Core Mobile (Production)** | `Flutter` `Dart` `Kotlin` (platform channels & Android services) `Java` & `Swift` (existing app maintenance) `GetX` `Riverpod` `BLoC` `Provider` `Clean Architecture` `go_router` |
| **Integrations & Quality (Production)** | `REST` `GraphQL Subscriptions` `SignalR` `Firebase` `Google Maps API` `Keycloak OIDC` `Telebirr / Chapa SDKs` `Unit & Widget Testing` `TalkBack & VoiceOver Accessibility` `Sentry` `GitHub Actions` `GitLab CI` `fastlane` |
| **Full-Stack, Backend & Cloud (Portfolio Track)** | `Python` `FastAPI` `SQLAlchemy` `Alembic` `PostgreSQL` `Redis` `TypeScript` `Node.js / NestJS` `Next.js` `React` `Docker` `Terraform` `OpenAPI` `Pytest` |

---

### Engineering Case Studies

Generalized technical write-ups with flow diagrams on my portfolio (no employer code, internal metrics, or proprietary details):

- [Recovering playback that has stalled](https://muhidin-portfolio.vercel.app/#engineering) — Watchdog timers, in-place recovery, and bounded player pools.
- [Live vehicle tracking over an unreliable network](https://muhidin-portfolio.vercel.app/#engineering) — Reconnecting hub client, group re-subscription, and bearing-interpolated markers.
- [A native payment SDK behind one Dart call](https://muhidin-portfolio.vercel.app/#engineering) — Clean platform-channel boundary keeping Dart UI free of native SDK details.

---

### How I Work

- **Tests ship with the code:** Behavior changes come paired with unit/widget/integration tests verified to pass in CI.
- **Real-device checks before review:** Visual, playback, and accessibility changes are checked on physical devices, including TalkBack and VoiceOver.
- **Small, single-purpose changes:** Commits and pull requests stay focused, readable, and easy to bisect or revert.
- **Root cause over symptoms:** Write down *why* a bug happened and fix the underlying cause rather than masking it.

---

### Public Engineering Roadmap

*Building one cohesive logistics platform across backend, AI, architecture, cloud, and offline-first mobile — independent of employer work.*

<img src="./assets/roadmap.svg" alt="5-Phase Public Engineering Roadmap" width="100%" />

---

### Education & Languages

- **B.Sc. in Information Technology** — Mettu University (2021)
- **Languages:** English (Professional working) · Amharic (Native) · Afaan Oromo (Native)

---

<div align="center">
  <sub>Open to international remote roles, technical leadership, and freelance mobile or full-stack engagements.<br />
  <a href="https://muhidin-portfolio.vercel.app">Portfolio</a> · <a href="https://www.linkedin.com/in/muhidin-nasir-796a72226">LinkedIn</a> · <a href="mailto:muhidinnasir48@gmail.com">muhidinnasir48@gmail.com</a></sub>
</div>
