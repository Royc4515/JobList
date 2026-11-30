# JobList — Job Search Tracker

My job-application pipeline. Each role lives in [`applications/`](applications/) as its own Markdown file (structured header + notes). To add one, copy [`templates/application.md`](templates/application.md), fill it in, then run:

```bash
python scripts/build_dashboard.py
```

The dashboard below is auto-generated — edit application files, not this block.

<!-- DASHBOARD:START -->

**98 applications** — **2** Interview · **2** In review · **37** Submitted · **23** Not submitted · **28** Rejected · **6** Dropped

## Next to submit

Not-submitted roles ranked by fit score out of 40 (rubric in [`PROFILE.md`](PROFILE.md)).

1. **30** [Alignerr — Software Engineer - Project Creation (freelance)](applications/alignerr-software-engineer-project-creation.md) · role 7 · stack 9 · gates 9 · path 5 — Paid to keep building one of Roy's own GitHub projects with a terminal AI coding assistant and pick the better AI answers; code stays his; needs a substantial own project (Fit Check / Leet-for-Berger qualify); side income, not a replacement for a student role
2. **29** [Marvell — AI research intern (2605267)](applications/marvell-ai-research-intern.md) · role 7 · stack 7 · gates 8 · path 7 — ML/AI for chip-design workflows - data pipelines, prototyping and evaluation in Python; enrolled-student gate passes; RAG and agentic workflows are preferred; gaps are PyTorch/TensorFlow model training and the chip-design domain; Marvell rejected the AI Infrastructure intern application
3. **28** [Linnovate — AI Product Builder](applications/linnovate-ai-product-builder.md) · role 9 · stack 8 · gates 4 · path 7 — Building and evaluating LLM agents, RAG indexes and MCP tools for enterprises - close to Roy's projects; Bnei Brak is next to Ramat Gan; but full time, 1+ years experience and posted a month ago; no formal eval-set experience
4. **28** [Monticello (MONTICELLOAM) — AI Engineer (new Israel office)](applications/monticello-ai-engineer.md) · role 8 · stack 8 · gates 5 · path 7 — US real-estate lender opening a Tel Aviv office; Python AI pipelines, Claude-based document extraction, agents and React internal tools - close to Roy's stack; no years required ("even if your experience doesn't match every bullet"); full time is the gate; no Snowflake/dbt/Airflow/AWS Bedrock
5. **27** [Amazon Web Services (AWS) — Associate Solutions Architect Internship 2027](applications/aws-associate-solutions-architect-intern-2027.md) · role 7 · stack 6 · gates 7 · path 7 — Cloud and GenAI solutions with customers, structured training; gate passes (penultimate/final year, graduating 2027-2028, Hebrew and English C1); full time for 3-6 months fits a summer; the posting also says "right to work in Spain" - likely an EMEA template line, check before applying
6. **27** [Millennium — 2027 Quantitative Developer Intern, Tel Aviv](applications/millennium-quantitative-developer-intern.md) · role 6 · stack 6 · gates 8 · path 7 — Production services, APIs and data pipelines that bring quant models to trading; graduation gate Dec 2027 - Jul 2028 passes (Feb 2028); Python/C++/Java and DS fit; probability, statistics and numerical computing are thinner; second of the two allowed Tel Aviv applications
7. **26** [Texas Instruments — DevOps SW Engineer Intern - WiFi & MCU SoC Hardware Development Group](applications/ti-devops-sw-engineer-intern.md) · role 7 · stack 7 · gates 6 · path 6 — Build a CI/CD pipeline (Bitbucket PRs triggering Jenkins jobs that run hardware verification tools); Python, shell, Git, Jenkins; CS student fits; "at least 2 years left" is an advantage Roy misses (about 3 semesters); AI coding assistant is an advantage; TI rejected the WiFi SW intern application in July
8. **25** [TASC — AI Adoption Specialist](applications/tasc-ai-adoption-specialist.md) · role 9 · stack 8 · gates 2 · path 6 — Training consultants on AI tools plus building simple automations and assistants - Roy's teaching, military training and Claude Code work fit almost exactly; but a finished B.Sc. is mandatory and the role is full time on-site, so the gate likely fails
9. **23** [Amazon (Annapurna Labs) — Software Development Student, AWS Annapurna Labs (Haifa)](applications/amazon-software-development-student-annapurna-haifa.md) · role 4 · stack 6 · gates 7 · path 6 — Low-level C/SRD networking in Haifa, no hybrid stated; studies gate passes (2+ semesters); Omer Barda referral already spent on MLIL; maybe
10. **20** [Mobileye — ML Software & Infrastructure Engineer (Student) - Hawkeye](applications/mobileye-ml-software-infrastructure-student.md) · role 7 · stack 5 · gates 5 · path 3 — Not on Mobileye's Lever board 2026-10-05 - very likely CLOSED; location/gates unknown
11. **17** [Keysight — Full Stack Dev Student](applications/keysight-full-stack-dev-student.md) · role 5 · stack 2 · gates 7 · path 3 — Hard C#/.NET requirement Roy does not have
12. **15** [Microsoft — Security Research Intern](applications/microsoft-security-research-intern.md) · role 2 · stack 1 · gates 9 · path 3 — Vulnerability research with no project in the field; cold big-brand

**Gated out (6)** - a hard gate failed; close or drop:
- [Amazon (Annapurna Labs) — Software Engineer Student, Virtual Platforms, Annapurna Labs](applications/amazon-sw-engineer-student-virtual-platforms.md) · role 6 · stack 5 · gates 0 · path 2 — GATED: requires at least 2 years remaining until graduation, Roy has about three semesters
- [CrowdStrike — Engineering Intern](applications/crowdstrike-engineering-intern.md) · role 6 · stack 5 · gates 0 · path 3 — NO LIVE POSTING as of 2026-09-30 - CrowdStrike Workday shows no intern roles in Israel; scanner will flag a new one
- [Google — Hardware/Electrical Engineering BS/MS Intern, 2027](applications/google-hardware-electrical-engineering-intern-2027.md) · role 1 · stack 1 · gates 0 · path 3 — GATED: requires an EE/Computer Engineering student with practical hardware experience (VLSI, ASIC, FPGA, verification); hardware is a Skip category; 12-month internship
- [IAI (Israel Aerospace Industries) - Elta — Software Development Student - C++ RT Embedded (147020)](applications/iai-elta-software-student-cpp-embedded-ashdod.md) · role 6 · stack 5 · gates 0 · path 4 — Gate fails - posting requires 2+ years of study remaining (mandatory), Roy has ~3 semesters (Feb 2028); C++ yes but no RT/embedded; Linux asked; 3 days/week on-site Ashdod mandatory
- [Samsung (SIRC) — Application Automation SW Student](applications/samsung-sirc-application-automation-sw-student.md) · role 7 · stack 7 · gates 0 · path 8 — Gate fails - must graduate after August 2028, Roy graduates Feb 2028; GPA 85+ also borderline (official transcript 84.47); stack fits (Python/C++, Claude Code, Flask/MongoDB)
- [Samsung Israel R&D Center (SIRC) — Algorithm's Infrastructure Student](applications/samsung-sirc-algorithms-infrastructure-student.md) · role 9 · stack 9 · gates 0 · path 8 — GATED: requires 2+ years left (Roy ~17 months). Otherwise the closest stack match found yet - AI agents and coding agents are a must-have, Python/React/CI tooling; 10 min from Ramat Gan; cold big brand.

**Posting closed (5)** - no longer open to applicants; drop when confirmed:
- [Mobileye — Data Analysis Engineer - Student Position (REM)](applications/mobileye-data-analysis-engineer-student.md) · role 6 · stack 7 · gates 5 · path 5 — Python data analysis on REM mapping/validation data fits Roy's data and Python work; gate is 3 office days a week in Jerusalem, a long commute from central Israel
- [Molex (Teramount) — Software Engineer - Student Position (196845)](applications/molex-teramount-software-engineer-student.md) · role 7 · stack 8 · gates 6 · path 4 — Python data pipelines, lab automation, GUIs and hardware-instrument integration; 3rd-year CS gate passes exactly; cost is 3 on-site days a week in Jerusalem; no contact there
- [SAP — Software Eng. Intern (Gateway)](applications/sap-software-eng-intern-gateway.md) · role 8 · stack 4 · gates 5 · path 7 — 3 semesters left passes; GPA 85+ borderline (85.09 vs transcript 84.47); posting CLOSED (careers.sap.com, 2026-10-05)
- [SAP — Software Engineering Intern - Unified Gateway](applications/sap-software-engineering-intern-unified-gateway.md) · role 6 · stack 3 · gates 5 · path 5 — 3 semesters left passes; GPA 85+ borderline (85.09 vs transcript 84.47); posting CLOSED (careers.sap.com, 2026-10-05)
- [SAP — Student Developer - Unified Gateway](applications/sap-student-developer-unified-gateway.md) · role 6 · stack 3 · gates 5 · path 5 — 3 semesters left passes; GPA 85+ borderline (85.09 vs transcript 84.47); posting CLOSED (careers.sap.com, 2026-10-05)

## Pipeline

### 💬 Interview (2)
- [GrowthSpace — AI Agent Designer (Part-Time)](applications/growthspace-ai-agent-designer-part-time.md)
- [MyPAS — AI Developer (junior, AI agents and automations)](applications/mypas-ai-developer.md)

### 🔎 In review (2)
- [Amazon — 2027 Software Dev Engineer Intern - Tel Aviv (10592104) / Haifa (10592105)](applications/amazon-sde-intern-2027-haifa.md)
- [Google — Part-Time Software Engineering BS/MS Intern, 2027](applications/google-part-time-swe-intern-2027.md)

### 📤 Submitted (37)
- [AI6Labs (Wearable Devices) — AI Engineer Student](applications/ai6labs-ai-engineer-student.md)
- [Alignerr — Software Engineer (AI Training) - freelance](applications/alignerr-software-engineer-ai-training.md)
- [Altera — Engineering Compute Student (R03491)](applications/altera-engineering-compute-student.md)
- [Apple — Software Engineering Student - Hardware org (200676939-0865)](applications/apple-software-engineering-student-hardware-2026.md)
- [Apple — SW Engineering Student (Herzliya)](applications/apple-sw-engineering-student-herzliya.md)
- [Apple — SW Engineering Student](applications/apple-sw-engineering-student-jerusalem.md)
- [ChargeAfter — Fullstack Engineer Intern](applications/chargeafter-fullstack-engineer-intern.md)
- [Claroty — Software Engineer - Student Position](applications/claroty-software-engineer-student.md)
- [Copyscape — Student Position - Algorithms & AI Developer](applications/copyscape-algorithms-ai-developer-student.md)
- [Earnix — Automation Engineer - Student Position (S0005, Java + Python)](applications/earnix-automation-engineer-student-java-s0005.md)
- [Earnix — Automation Engineer - Student Position](applications/earnix-automation-engineer-student.md)
- [Elbit Systems — Software Developer Student - Netanya (Req 6355)](applications/elbit-software-developer-student-netanya.md)
- [Elbit Systems — Software Engineering Student - Modi'in (Req 6608)](applications/elbit-software-engineering-student-modiin-6608.md)
- [Elbit Systems — Software Engineering Student - Modi'in (Req 6610)](applications/elbit-software-engineering-student-modiin.md)
- [F5 — Software Development Intern - WAF & WAAP](applications/f5-software-development-intern-waf-waap.md)
- [Google — Student Researcher, 2027](applications/google-student-researcher-2027.md)
- [Helfy — Junior AI Full Stack Developer (4F.571)](applications/helfy-junior-ai-full-stack-developer.md)
- [IAI (Israel Aerospace Industries) — Software Development Student](applications/iai-software-development-student-ashdod.md)
- [IAI (Israel Aerospace Industries) - Elta — AI Student - Elta Land Systems (147135)](applications/iai-elta-ai-student-ashdod.md)
- [IAI (Israel Aerospace Industries) - Elta — Signal Processing Software Student (147022)](applications/iai-elta-signal-processing-software-student-ashdod.md)
- [IAI (Israel Aerospace Industries) - Elta — Software Development Student - C#/WPF, C2 systems (147023)](applications/iai-elta-software-student-csharp-ashdod.md)
- [Intel — AI Product Analyst Student - AI Solutions Group (JR0284923)](applications/intel-ai-product-analyst-student.md)
- [Marvell — System Chip Validation Intern (2604495)](applications/marvell-system-chip-validation-intern.md)
- [Millennium — 2027 Applied AI Engineer Intern, Tel Aviv (REQ-30173)](applications/millennium-applied-ai-engineer-intern-2027-tel-aviv.md)
- [Mobileye — Algorithm SW Developer Student - Calibration Team](applications/mobileye-algorithm-sw-developer-student-calibration.md)
- [Mobileye — Operating System Architecture Student](applications/mobileye-os-architecture-student-haifa.md)
- [Mobileye — Python Developer - Student Position (Road algorithm team)](applications/mobileye-python-developer-student-jerusalem.md)
- [Mobileye — Software Engineer Student Position](applications/mobileye-software-engineer-student.md)
- [NVIDIA — Software Engineering Student - DPU BMC Development (JR2028974)](applications/nvidia-software-engineering-student-dpu-bmc.md)
- [Optimum EDA and CAD Services — Computer Science Student (Final Year)](applications/optimum-eda-computer-science-student-final-year.md)
- [Qualcomm — Intern FY27 - AI Driven Test Automation Engineer (3092068)](applications/qualcomm-intern-fy27-ai-test-automation.md)
- [Scotty — AI Engineer (Student / Part-Time)](applications/scotty-ai-engineer-student.md)
- [SkyGini — AI-Native Junior Software Engineer](applications/skygini-ai-native-junior-software-engineer.md)
- [Upstream Security — Data Analyst (Student Position)](applications/upstream-data-analyst-student.md)
- [Upwind — Software Engineer Intern (Backend Engineer - Student Position)](applications/upwind-software-engineer-intern-backend.md)
- [Waterfall Security Solutions — Full Stack Developer (Student)](applications/waterfall-security-full-stack-developer.md)
- [מערך הדיגיטל הלאומי — סטודנט/ית מפתח/ת Design System](applications/national-digital-agency-design-system-student.md)

### 📝 Not submitted (23)
- [Alignerr — Software Engineer - Project Creation (freelance)](applications/alignerr-software-engineer-project-creation.md)
- [Amazon (Annapurna Labs) — Software Development Student, AWS Annapurna Labs (Haifa)](applications/amazon-software-development-student-annapurna-haifa.md)
- [Amazon (Annapurna Labs) — Software Engineer Student, Virtual Platforms, Annapurna Labs](applications/amazon-sw-engineer-student-virtual-platforms.md)
- [Amazon Web Services (AWS) — Associate Solutions Architect Internship 2027](applications/aws-associate-solutions-architect-intern-2027.md)
- [CrowdStrike — Engineering Intern](applications/crowdstrike-engineering-intern.md)
- [Google — Hardware/Electrical Engineering BS/MS Intern, 2027](applications/google-hardware-electrical-engineering-intern-2027.md)
- [IAI (Israel Aerospace Industries) - Elta — Software Development Student - C++ RT Embedded (147020)](applications/iai-elta-software-student-cpp-embedded-ashdod.md)
- [Keysight — Full Stack Dev Student](applications/keysight-full-stack-dev-student.md)
- [Linnovate — AI Product Builder](applications/linnovate-ai-product-builder.md)
- [Marvell — AI research intern (2605267)](applications/marvell-ai-research-intern.md)
- [Microsoft — Security Research Intern](applications/microsoft-security-research-intern.md)
- [Millennium — 2027 Quantitative Developer Intern, Tel Aviv](applications/millennium-quantitative-developer-intern.md)
- [Mobileye — Data Analysis Engineer - Student Position (REM)](applications/mobileye-data-analysis-engineer-student.md)
- [Mobileye — ML Software & Infrastructure Engineer (Student) - Hawkeye](applications/mobileye-ml-software-infrastructure-student.md)
- [Molex (Teramount) — Software Engineer - Student Position (196845)](applications/molex-teramount-software-engineer-student.md)
- [Monticello (MONTICELLOAM) — AI Engineer (new Israel office)](applications/monticello-ai-engineer.md)
- [Samsung (SIRC) — Application Automation SW Student](applications/samsung-sirc-application-automation-sw-student.md)
- [Samsung Israel R&D Center (SIRC) — Algorithm's Infrastructure Student](applications/samsung-sirc-algorithms-infrastructure-student.md)
- [SAP — Software Eng. Intern (Gateway)](applications/sap-software-eng-intern-gateway.md)
- [SAP — Software Engineering Intern - Unified Gateway](applications/sap-software-engineering-intern-unified-gateway.md)
- [SAP — Student Developer - Unified Gateway](applications/sap-student-developer-unified-gateway.md)
- [TASC — AI Adoption Specialist](applications/tasc-ai-adoption-specialist.md)
- [Texas Instruments — DevOps SW Engineer Intern - WiFi & MCU SoC Hardware Development Group](applications/ti-devops-sw-engineer-intern.md)

### ❌ Rejected (28)
- [Amazon — 2026 Software Dev Engineer Intern - Haifa, Israel (3147202)](applications/amazon-software-dev-engineer-intern-haifa.md)
- [Artlist — Junior Full Stack Developer (Payment Team, Growth Group)](applications/artlist-junior-full-stack-developer.md)
- [Astera Labs — (ראה מייל לפרטי המשרה)](applications/astera-labs-see-email.md)
- [Ceva — Architecture Software Tools Developer Student](applications/ceva-architecture-software-tools-developer-student.md)
- [ChargeAfter — Integration Engineer Intern - Operations Group](applications/chargeafter-integration-engineer-intern.md)
- [Check Point — Software Developer - Student Position (AI POCs team)](applications/checkpoint-software-developer-student-ai-pocs.md)
- [Chef.i — Full-Stack Developer (Student/Junior)](applications/chefi-full-stack-developer.md)
- [Dell Technologies — Software Engineer Student - Glil Yam (ID: 292526)](applications/dell-software-engineer-student-glil-yam.md)
- [FIL Robotics (Fives) — Junior Software Engineer - Student Position (Ref 6148)](applications/fil-robotics-junior-software-engineer-student.md)
- [Fullpath — Junior Backend Engineer](applications/fullpath-junior-backend-engineer.md)
- [Intel — Wi-Fi Driver Software Developer Student (JR0284349)](applications/intel-wifi-driver-software-developer-student.md)
- [Marvell — AI Infrastructure Engineer Intern (CTO Office AI Research, 2604499)](applications/marvell-ai-infrastructure-engineer-intern.md)
- [Mobileye — Algorithm Developer Student](applications/mobileye-algorithm-developer-student.md)
- [Mobileye — Software CI and Automation Student (EPG CI team)](applications/mobileye-software-ci-automation-student.md)
- [NiCE — DevOps Student (Associate DevOps Engineer, CSA team)](applications/nice-devops-student.md)
- [Red Hat — Software Engineering Intern - Ecosystem Engineering (Special Projects) R-055020](applications/redhat-software-engineering-intern-ecosystem.md)
- [SAP — Cloud Platform Engineer - Student (Java, UCP team) (Req 459254)](applications/sap-cloud-platform-engineer-student-java.md)
- [SAP — Student Developer - SAP BTP - CCS (ID 443334)](applications/sap-student-developer-btp-ccs.md)
- [SAP — Student DevOps](applications/sap-student-devops.md)
- [SAP — Student Software Engineer - Cloud, Big Data, Billing & AI (REF2030D)](applications/sap-student-software-engineer-finops-billing-ai.md)
- [SentinelOne — macOS Software Engineering Intern](applications/sentinelone-macos-software-engineering-intern.md)
- [SentinelOne — Software Engineer Intern (Backend)](applications/sentinelone-software-engineer-intern.md)
- [Siemens Industry Software Ltd. — AI Research Student (Job ID 512848)](applications/siemens-ai-research-student-512848.md)
- [Siemens Industry Software Ltd. — Application Engineering Student (Job ID 512845)](applications/siemens-application-engineering-student-512845.md)
- [Siemens Industry Software Ltd. — Software Engineering Student](applications/siemens-software-engineering-student.md)
- [Taboola — Software Engineer Intern](applications/taboola-software-engineer-intern.md)
- [Texas Instruments — WiFi Software Development Intern (25007138)](applications/ti-wifi-software-development-intern.md)
- [Wix — (ראה מייל לפרטי המשרה)](applications/wix-see-email.md)

### 🚫 Dropped (6)
- [Amazon (Annapurna Labs) — Software Development Student, MLIL - Integration Validation](applications/amazon-sw-dev-student-mlil-integration-validation.md)
- [Microsoft — Data Science Intern (200062523)](applications/microsoft-data-science-intern-herzliya.md)
- [NSO Group — Software Developer - Student Position](applications/nso-group-software-developer-student.md)
- [Personetics — AI & Automation Specialist Student](applications/personetics-ai-automation-specialist-student.md)
- [Qualcomm — FY27 - AI Driven Test Automation Engineering Intern (3097366)](applications/qualcomm-ai-driven-test-automation-intern-3097366.md)
- [Rafael — CS Student - AI-Based Application Development (13481)](applications/rafael-ai-applications-student.md)

## All applications

| Company | Role | Status | Fit | Applied | Follow-up |
| --- | --- | --- | --- | --- | --- |
| [Alignerr](applications/alignerr-software-engineer-project-creation.md) | Software Engineer - Project Creation (freelance) | 📝 Not submitted | 30 | — | — |
| [Amazon (Annapurna Labs)](applications/amazon-software-development-student-annapurna-haifa.md) | Software Development Student, AWS Annapurna Labs (Haifa) | 📝 Not submitted | 23 | — | — |
| [Amazon (Annapurna Labs)](applications/amazon-sw-dev-student-mlil-integration-validation.md) | Software Development Student, MLIL - Integration Validation | 🚫 Dropped | 30 | — | — |
| [Amazon (Annapurna Labs)](applications/amazon-sw-engineer-student-virtual-platforms.md) | Software Engineer Student, Virtual Platforms, Annapurna Labs | 📝 Not submitted | gated | — | — |
| [Amazon Web Services (AWS)](applications/aws-associate-solutions-architect-intern-2027.md) | Associate Solutions Architect Internship 2027 | 📝 Not submitted | 27 | — | — |
| [CrowdStrike](applications/crowdstrike-engineering-intern.md) | Engineering Intern | 📝 Not submitted | gated | — | — |
| [Google](applications/google-hardware-electrical-engineering-intern-2027.md) | Hardware/Electrical Engineering BS/MS Intern, 2027 | 📝 Not submitted | gated | — | — |
| [IAI (Israel Aerospace Industries) - Elta](applications/iai-elta-software-student-cpp-embedded-ashdod.md) | Software Development Student - C++ RT Embedded (147020) | 📝 Not submitted | gated | — | — |
| [Keysight](applications/keysight-full-stack-dev-student.md) | Full Stack Dev Student | 📝 Not submitted | 17 | — | — |
| [Linnovate](applications/linnovate-ai-product-builder.md) | AI Product Builder | 📝 Not submitted | 28 | — | — |
| [Marvell](applications/marvell-ai-research-intern.md) | AI research intern (2605267) | 📝 Not submitted | 29 | — | — |
| [Microsoft](applications/microsoft-data-science-intern-herzliya.md) | Data Science Intern (200062523) | 🚫 Dropped | gated | — | — |
| [Microsoft](applications/microsoft-security-research-intern.md) | Security Research Intern | 📝 Not submitted | 15 | — | — |
| [Millennium](applications/millennium-quantitative-developer-intern.md) | 2027 Quantitative Developer Intern, Tel Aviv | 📝 Not submitted | 27 | — | — |
| [Mobileye](applications/mobileye-data-analysis-engineer-student.md) | Data Analysis Engineer - Student Position (REM) | 📝 Not submitted | 23 | — | — |
| [Mobileye](applications/mobileye-ml-software-infrastructure-student.md) | ML Software & Infrastructure Engineer (Student) - Hawkeye | 📝 Not submitted | 20 | — | — |
| [Molex (Teramount)](applications/molex-teramount-software-engineer-student.md) | Software Engineer - Student Position (196845) | 📝 Not submitted | 25 | — | — |
| [Monticello (MONTICELLOAM)](applications/monticello-ai-engineer.md) | AI Engineer (new Israel office) | 📝 Not submitted | 28 | — | — |
| [NSO Group](applications/nso-group-software-developer-student.md) | Software Developer - Student Position | 🚫 Dropped | gated | — | — |
| [Personetics](applications/personetics-ai-automation-specialist-student.md) | AI & Automation Specialist Student | 🚫 Dropped | gated | — | — |
| [Qualcomm](applications/qualcomm-ai-driven-test-automation-intern-3097366.md) | FY27 - AI Driven Test Automation Engineering Intern (3097366) | 🚫 Dropped | gated | — | — |
| [Rafael](applications/rafael-ai-applications-student.md) | CS Student - AI-Based Application Development (13481) | 🚫 Dropped | 33 | — | — |
| [Samsung Israel R&D Center (SIRC)](applications/samsung-sirc-algorithms-infrastructure-student.md) | Algorithm's Infrastructure Student | 📝 Not submitted | gated | — | — |
| [Samsung (SIRC)](applications/samsung-sirc-application-automation-sw-student.md) | Application Automation SW Student | 📝 Not submitted | gated | — | — |
| [SAP](applications/sap-software-eng-intern-gateway.md) | Software Eng. Intern (Gateway) | 📝 Not submitted | 24 | — | — |
| [SAP](applications/sap-software-engineering-intern-unified-gateway.md) | Software Engineering Intern - Unified Gateway | 📝 Not submitted | 19 | — | TBD |
| [SAP](applications/sap-student-developer-unified-gateway.md) | Student Developer - Unified Gateway | 📝 Not submitted | 19 | — | TBD |
| [Siemens Industry Software Ltd.](applications/siemens-ai-research-student-512848.md) | AI Research Student (Job ID 512848) | ❌ Rejected | — | — | — |
| [Siemens Industry Software Ltd.](applications/siemens-application-engineering-student-512845.md) | Application Engineering Student (Job ID 512845) | ❌ Rejected | — | — | — |
| [TASC](applications/tasc-ai-adoption-specialist.md) | AI Adoption Specialist | 📝 Not submitted | 25 | — | — |
| [Texas Instruments](applications/ti-devops-sw-engineer-intern.md) | DevOps SW Engineer Intern - WiFi & MCU SoC Hardware Development Group | 📝 Not submitted | 26 | — | — |
| [Helfy](applications/helfy-junior-ai-full-stack-developer.md) | Junior AI Full Stack Developer (4F.571) | 📤 Submitted | 27 | 2026-11-30 | 2026-12-14 |
| [SkyGini](applications/skygini-ai-native-junior-software-engineer.md) | AI-Native Junior Software Engineer | 📤 Submitted | 30 | 2026-11-30 | 2026-12-14 |
| [MyPAS](applications/mypas-ai-developer.md) | AI Developer (junior, AI agents and automations) | 💬 Interview | 30 | 2026-11-24 | — |
| [Alignerr](applications/alignerr-software-engineer-ai-training.md) | Software Engineer (AI Training) - freelance | 📤 Submitted | 28 | 2026-11-22 | — |
| [Altera](applications/altera-engineering-compute-student.md) | Engineering Compute Student (R03491) | 📤 Submitted | 25 | 2026-11-22 | 2026-12-06 |
| [Millennium](applications/millennium-applied-ai-engineer-intern-2027-tel-aviv.md) | 2027 Applied AI Engineer Intern, Tel Aviv (REQ-30173) | 📤 Submitted | 27 | 2026-11-22 | — |
| [Mobileye](applications/mobileye-algorithm-sw-developer-student-calibration.md) | Algorithm SW Developer Student - Calibration Team | 📤 Submitted | 30 | 2026-11-22 | 2026-12-06 |
| [Upwind](applications/upwind-software-engineer-intern-backend.md) | Software Engineer Intern (Backend Engineer - Student Position) | 📤 Submitted | 27 | 2026-11-22 | — |
| [Earnix](applications/earnix-automation-engineer-student-java-s0005.md) | Automation Engineer - Student Position (S0005, Java + Python) | 📤 Submitted | 27 | 2026-11-17 | — |
| [Scotty](applications/scotty-ai-engineer-student.md) | AI Engineer (Student / Part-Time) | 📤 Submitted | 32 | 2026-11-16 | — |
| [NVIDIA](applications/nvidia-software-engineering-student-dpu-bmc.md) | Software Engineering Student - DPU BMC Development (JR2028974) | 📤 Submitted | 23 | 2026-11-11 | — |
| [Amazon](applications/amazon-sde-intern-2027-haifa.md) | 2027 Software Dev Engineer Intern - Tel Aviv (10592104) / Haifa (10592105) | 🔎 In review | 28 | 2026-11-08 | — |
| [Copyscape](applications/copyscape-algorithms-ai-developer-student.md) | Student Position - Algorithms & AI Developer | 📤 Submitted | 31 | 2026-11-08 | — |
| [Earnix](applications/earnix-automation-engineer-student.md) | Automation Engineer - Student Position | 📤 Submitted | 27 | 2026-11-04 | 2026-11-18 |
| [Apple](applications/apple-software-engineering-student-hardware-2026.md) | Software Engineering Student - Hardware org (200676939-0865) | 📤 Submitted | 21 | 2026-10-25 | — |
| [Artlist](applications/artlist-junior-full-stack-developer.md) | Junior Full Stack Developer (Payment Team, Growth Group) | ❌ Rejected | 27 | 2026-10-25 | — |
| [ChargeAfter](applications/chargeafter-fullstack-engineer-intern.md) | Fullstack Engineer Intern | 📤 Submitted | gated | 2026-10-25 | — |
| [Google](applications/google-student-researcher-2027.md) | Student Researcher, 2027 | 📤 Submitted | 26 | 2026-10-25 | 2026-12-06 |
| [SAP](applications/sap-student-software-engineer-finops-billing-ai.md) | Student Software Engineer - Cloud, Big Data, Billing & AI (REF2030D) | ❌ Rejected | 27 | 2026-10-25 | — |
| [IAI (Israel Aerospace Industries) - Elta](applications/iai-elta-signal-processing-software-student-ashdod.md) | Signal Processing Software Student (147022) | 📤 Submitted | gated | 2026-10-14 | 2026-10-21 |
| [IAI (Israel Aerospace Industries) - Elta](applications/iai-elta-software-student-csharp-ashdod.md) | Software Development Student - C#/WPF, C2 systems (147023) | 📤 Submitted | gated | 2026-10-14 | 2026-10-21 |
| [Marvell](applications/marvell-system-chip-validation-intern.md) | System Chip Validation Intern (2604495) | 📤 Submitted | gated | 2026-10-12 | 2026-10-22 |
| [Taboola](applications/taboola-software-engineer-intern.md) | Software Engineer Intern | ❌ Rejected | 20 | 2026-10-08 | 2026-10-22 |
| [GrowthSpace](applications/growthspace-ai-agent-designer-part-time.md) | AI Agent Designer (Part-Time) | 💬 Interview | 25 | 2026-10-06 | 2026-10-16 |
| [IAI (Israel Aerospace Industries) - Elta](applications/iai-elta-ai-student-ashdod.md) | AI Student - Elta Land Systems (147135) | 📤 Submitted | 23 | 2026-10-06 | 2026-10-20 |
| [Upstream Security](applications/upstream-data-analyst-student.md) | Data Analyst (Student Position) | 📤 Submitted | 24 | 2026-10-06 | 2026-10-20 |
| [Claroty](applications/claroty-software-engineer-student.md) | Software Engineer - Student Position | 📤 Submitted | 24 | 2026-10-04 | 2026-10-18 |
| [F5](applications/f5-software-development-intern-waf-waap.md) | Software Development Intern - WAF & WAAP | 📤 Submitted | 22 | 2026-10-04 | 2026-10-18 |
| [FIL Robotics (Fives)](applications/fil-robotics-junior-software-engineer-student.md) | Junior Software Engineer - Student Position (Ref 6148) | ❌ Rejected | 26 | 2026-10-01 | 2026-10-15 |
| [Google](applications/google-part-time-swe-intern-2027.md) | Part-Time Software Engineering BS/MS Intern, 2027 | 🔎 In review | 27 | 2026-10-01 | 2026-10-29 |
| [Marvell](applications/marvell-ai-infrastructure-engineer-intern.md) | AI Infrastructure Engineer Intern (CTO Office AI Research, 2604499) | ❌ Rejected | 24 | 2026-10-01 | 2026-10-15 |
| [Optimum EDA and CAD Services](applications/optimum-eda-computer-science-student-final-year.md) | Computer Science Student (Final Year) | 📤 Submitted | 23 | 2026-10-01 | 2026-10-15 |
| [IAI (Israel Aerospace Industries)](applications/iai-software-development-student-ashdod.md) | Software Development Student | 📤 Submitted | — | 2026-09-14 | — |
| [SAP](applications/sap-cloud-platform-engineer-student-java.md) | Cloud Platform Engineer - Student (Java, UCP team) (Req 459254) | ❌ Rejected | — | 2026-08-25 | — |
| [Ceva](applications/ceva-architecture-software-tools-developer-student.md) | Architecture Software Tools Developer Student | ❌ Rejected | gated | 2026-08-24 | — |
| [Check Point](applications/checkpoint-software-developer-student-ai-pocs.md) | Software Developer - Student Position (AI POCs team) | ❌ Rejected | — | 2026-08-24 | — |
| [Elbit Systems](applications/elbit-software-engineering-student-modiin-6608.md) | Software Engineering Student - Modi'in (Req 6608) | 📤 Submitted | — | 2026-08-24 | — |
| [NiCE](applications/nice-devops-student.md) | DevOps Student (Associate DevOps Engineer, CSA team) | ❌ Rejected | — | 2026-08-24 | 2026-09-07 |
| [ChargeAfter](applications/chargeafter-integration-engineer-intern.md) | Integration Engineer Intern - Operations Group | ❌ Rejected | 26 | 2026-08-17 | — |
| [Mobileye](applications/mobileye-software-ci-automation-student.md) | Software CI and Automation Student (EPG CI team) | ❌ Rejected | — | 2026-08-16 | — |
| [SAP](applications/sap-student-developer-btp-ccs.md) | Student Developer - SAP BTP - CCS (ID 443334) | ❌ Rejected | — | 2026-08-11 | — |
| [SAP](applications/sap-student-devops.md) | Student DevOps | ❌ Rejected | 18 | 2026-08-11 | — |
| [Intel](applications/intel-ai-product-analyst-student.md) | AI Product Analyst Student - AI Solutions Group (JR0284923) | 📤 Submitted | — | 2026-08-10 | — |
| [SentinelOne](applications/sentinelone-macos-software-engineering-intern.md) | macOS Software Engineering Intern | ❌ Rejected | — | 2026-08-10 | — |
| [SentinelOne](applications/sentinelone-software-engineer-intern.md) | Software Engineer Intern (Backend) | ❌ Rejected | — | 2026-08-10 | — |
| [Elbit Systems](applications/elbit-software-engineering-student-modiin.md) | Software Engineering Student - Modi'in (Req 6610) | 📤 Submitted | — | 2026-08-09 | — |
| [Mobileye](applications/mobileye-algorithm-developer-student.md) | Algorithm Developer Student | ❌ Rejected | — | 2026-08-09 | — |
| [Mobileye](applications/mobileye-os-architecture-student-haifa.md) | Operating System Architecture Student | 📤 Submitted | — | 2026-08-09 | — |
| [Mobileye](applications/mobileye-python-developer-student-jerusalem.md) | Python Developer - Student Position (Road algorithm team) | 📤 Submitted | — | 2026-08-09 | — |
| [Mobileye](applications/mobileye-software-engineer-student.md) | Software Engineer Student Position | 📤 Submitted | — | 2026-08-05 | — |
| [Apple](applications/apple-sw-engineering-student-herzliya.md) | SW Engineering Student (Herzliya) | 📤 Submitted | — | 2026-07-31 | 2026-08-14 |
| [Apple](applications/apple-sw-engineering-student-jerusalem.md) | SW Engineering Student | 📤 Submitted | — | 2026-07-31 | 2026-08-14 |
| [Amazon](applications/amazon-software-dev-engineer-intern-haifa.md) | 2026 Software Dev Engineer Intern - Haifa, Israel (3147202) | ❌ Rejected | — | 2026-07-23 | — |
| [Texas Instruments](applications/ti-wifi-software-development-intern.md) | WiFi Software Development Intern (25007138) | ❌ Rejected | — | 2026-07-23 | — |
| [Fullpath](applications/fullpath-junior-backend-engineer.md) | Junior Backend Engineer | ❌ Rejected | — | 2026-07-21 | — |
| [Qualcomm](applications/qualcomm-intern-fy27-ai-test-automation.md) | Intern FY27 - AI Driven Test Automation Engineer (3092068) | 📤 Submitted | — | 2026-06-29 | — |
| [מערך הדיגיטל הלאומי](applications/national-digital-agency-design-system-student.md) | סטודנט/ית מפתח/ת Design System | 📤 Submitted | — | 2026-06-24 | — |
| [Siemens Industry Software Ltd.](applications/siemens-software-engineering-student.md) | Software Engineering Student | ❌ Rejected | — | 2026-06-23 | — |
| [AI6Labs (Wearable Devices)](applications/ai6labs-ai-engineer-student.md) | AI Engineer Student | 📤 Submitted | — | 2026-06-21 | — |
| [Chef.i](applications/chefi-full-stack-developer.md) | Full-Stack Developer (Student/Junior) | ❌ Rejected | — | 2026-06-21 | — |
| [Astera Labs](applications/astera-labs-see-email.md) | (ראה מייל לפרטי המשרה) | ❌ Rejected | — | 2026-06-16 | — |
| [Waterfall Security Solutions](applications/waterfall-security-full-stack-developer.md) | Full Stack Developer (Student) | 📤 Submitted | — | 2026-06-03 | — |
| [Elbit Systems](applications/elbit-software-developer-student-netanya.md) | Software Developer Student - Netanya (Req 6355) | 📤 Submitted | — | 2026-06-02 | — |
| [Intel](applications/intel-wifi-driver-software-developer-student.md) | Wi-Fi Driver Software Developer Student (JR0284349) | ❌ Rejected | — | 2026-06-02 | — |
| [Dell Technologies](applications/dell-software-engineer-student-glil-yam.md) | Software Engineer Student - Glil Yam (ID: 292526) | ❌ Rejected | — | 2026-05-20 | — |
| [Red Hat](applications/redhat-software-engineering-intern-ecosystem.md) | Software Engineering Intern - Ecosystem Engineering (Special Projects) R-055020 | ❌ Rejected | — | 2026-05-18 | 2026-05-18 |
| [Wix](applications/wix-see-email.md) | (ראה מייל לפרטי המשרה) | ❌ Rejected | — | 2026-05-11 | — |

## Networking leads

**17 leads** — **1** Responded · **4** Referred · **1** Intro requested · **6** Contacted · **5** To contact

| Company | Contact | Connection | Target role | Status | Follow-up |
| --- | --- | --- | --- | --- | --- |
| [Droxi.ai (and his network: BlueVine, Ben-Gurion University alumni)](leads/tomer-shmargad-cafe.md) | Tomer Shmargad - linkedin.com/in/tomer-shmargad-24b7a1aa | inside | Student developer at Droxi (AI clinical products), or intros in his network | 🟢 Responded | — |
| [Apple](leads/apple-dolev-orgad-referral.md) | Dolev Orgad | inside | SW Engineering Student (Jerusalem / Herzliya) | ✅ Referred | 2026-07-28 |
| [Mobileye](leads/mobileye-shlomo-ron-via-tomer.md) | Shlomo Ron (Mobileye, Jerusalem) - linkedin.com/in/shlomo-ron-3222a1177 - via Tomer Shmargad | knows-someone | Algorithm SW Developer Student - Calibration Team (Jerusalem) | ✅ Referred | 2026-10-15 |
| [Rafael](leads/rafael-moshe-pnini-via-tomer.md) | Moshe Pnini (Rafael) - linkedin.com/in/moshe-pnini-b7b0ba133 - via Tomer Shmargad | knows-someone | CS Student - AI-Based Application Development (13481), Machon David (Krayot) | ✅ Referred | 2026-10-15 |
| [Samsung (SIRC - Samsung Israel R&D Center)](leads/samsung-recruiter.md) | Malka Izmailov - Talent Acquisition & Sourcing Specialist, Samsung (SIRC) - linkedin.com/in/malka-izmailov-57816b279 | recruiter | Application Automation SW Student; Algorithm's Infrastructure Student | ✅ Referred | — |
| [Amazon](leads/amazon-omer-barda-referral.md) | Omer Barda | inside | Software Development Student, MLIL - Integration Validation (amazon.jobs Job ID 10506889) | 🤝 Intro requested | 2026-10-04 |
| [Various (his network)](leads/amir-levy-family.md) | Amir Levy - linkedin.com/in/amir-levy-8a1b87 | knows-someone | Any student software / AI role - forwards Roy's CV in his groups | 📨 Contacted | — |
| [Atera / NiCE](leads/atera-ex-nice-shay.md) | Shay Kopilevich (shay.k@atera.com) - linkedin.com/in/shay-kopilevich-25b828145 | inside | Student Developer - AI agents (Atera), or via NiCE / Kravi Tech | 📨 Contacted | 2026-10-19 |
| [Cellebrite](leads/cellebrite-afik-referral.md) | Afik Friedberg - linkedin.com/in/afik-friedberg | knows-someone | Associate Software Engineer | 📨 Contacted | — |
| [IAI (Israel Aerospace Industries)](leads/iai-mesayaatech-nitay.md) | Nitay (Mesayaatech) - nitay@mesayaatech.co.il | recruiter | Any IAI student software / AI role | 📨 Contacted | 2026-10-21 |
| [Mobileye](leads/mobileye-afik-referral.md) | Afik Friedberg - linkedin.com/in/afik-friedberg | knows-someone | Python Developer - Student Position (Jerusalem) | 📨 Contacted | — |
| [Motorola Solutions](leads/motorola-afik-referral.md) | Afik Friedberg - linkedin.com/in/afik-friedberg | knows-someone | Student - Software Engineer (R66325) | 📨 Contacted | — |
| [Taldor (and her network: SAP ecosystem, IT services, consultant placement)](leads/gali-shamra-darmon-mom.md) | Gali Shamra Darmon - VP Division Consultants and SAP at Taldor - linkedin.com/in/gali-shamra-darmon-34b0465 | knows-someone | SAP Israel student roles; Taldor; general recruiting intros | 🔵 To contact | — |
| [Hemispheric](leads/hemispheric-cold-outreach.md) | Hagai Lalazar (co-founder, computational neuroscientist) / Gidi Littwin (co-founder) | cold | Student / intern - NeuroAI (no specific req open) | 🔵 To contact | 2026-08-23 |
| [—](leads/network-map.md) | — | — | — | 🔵 To contact | — |
| [SAP](leads/sap-noam-community.md) | Noam | inside | Student DevOps | 🔵 To contact | — |
| [SAP](leads/sap-oriyah-community.md) | Oriyah | inside | Software Eng. Intern (Gateway) | 🔵 To contact | — |

<!-- DASHBOARD:END -->
