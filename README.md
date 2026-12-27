# JobList — Job Search Tracker

My job-search pipeline, kept here as the single source of truth so it can be read and
edited by hand from anywhere. How it is organised and how to change it:
[`WORKFLOW.md`](WORKFLOW.md).

- [`applications/`](applications/) - one file per role: status, dates, CV sent, contacts, next step, dated log
- [`leads/`](leads/) - one file per networking contact; [`leads/network-map.md`](leads/network-map.md) says who to ask where
- [`cvs/`](cvs/README.md) - every CV PDF, and an index of which CV went to which role (generated)
- [`prep/`](prep/) - interview and assignment prep kits
- [`templates/`](templates/) - copy one to add a role or a lead

Editing by hand: change the file (status, `next_step`, a dated line under `## Notes`), then run

```bash
python3 scripts/build_dashboard.py
```

and commit. The dashboard below is auto-generated — edit the files, not this block.

<!-- DASHBOARD:START -->

**114 applications** — **2** Interview · **4** In review · **44** Submitted · **20** Not submitted · **38** Rejected · **6** Dropped

## Questions for Roy (2)

- 2026-12-19 (claude-thread) How did the AiweOn interview on 10.12 end? - applications/aiweon-ai-builder.md
- 2026-12-19 (claude-thread) Did the 13.12 applications to abra and Holosis go through? Gmail has no confirmation. - applications/abra-ai-automation-student.md, applications/holosis-health-data-collection.md

## Latest activity

- 2026-12-27 10:56 | claude-thread | Thinkz (Spora) and Palo Alto Networks (Koi) prepared for submission at Roy's ask (Roy in chat, 27.12 10:48): CVs Spora_FullStack and PaloAlto_Koi in cvs/ (one page, text checked), tailor_cv.py option keep_teaching, handoff to muse in submissions/2026-12-27-muse-handoff-thinkz-koi.md with the full Thinkz email | Open: both not-submitted; Roy has to read the Thinkz email and its bug story before it goes out; LinkedIn was not opened, so the Koi form is unknown | Next: muse sends the Thinkz email after Roy's go and applies to Koi on LinkedIn, then updates both files only on proof
- 2026-12-27 10:55 | claude-thread | Added three not-submitted roles from a LinkedIn roundup Roy sent: Thinkz (Spora) Junior Full-Stack, Palo Alto Networks (Koi) Customer Engineer contractor, Morphisec Junior Backend | Open: Mobileye's three student roles from the roundup were not on its careers page (only a NOC student role with nights and weekends); Othello's analyst role not found; LinkedIn itself was not read | Next: Roy picks which to apply to, then tailor CVs
- 2026-12-27 04:36 | claude-thread | Gmail check for the four 27.12 roles: ServiceNow confirmation mail arrived 27.12 01:11 (noreply@careers.servicenow.com, application received); Begun mail 27.12 01:16 (team@begun.expert): next step is a 15-minute conversation with its AI voice agent, no deadline stated; nothing from Intuit or Synopsys. Statuses in the repo already match. Dashboard rebuilt | Open: skipped the four role files because muse's claim (00:17) is under 6 hours old, so gmail/next_step in the Begun and ServiceNow files still say no mail; Begun voice conversation and the Intuit and Synopsys accounts are Roy's steps | Next: muse, or claude-thread once the claim ends, copies the two mails into those files; muse finishes Intuit and Synopsys with Roy
- 2026-12-27 01:10 | muse | Begun AI Engineer and ServiceNow Associate SDE Intern (JBR0002611) submitted with Roy; ServiceNow confirmation page jobId=5985; no confirmation emails in Gmail as of check | Open: Intuit and Synopsys still pending (claim kept); dashboard not rebuilt, connector text-only | Next: finish Intuit and Synopsys with Roy; follow up Begun/ServiceNow 2027-01-10 if silent
- 2026-12-27 00:13 | claude-thread | Handoff to muse at Roy's ask (Roy in chat, 27.12 00:09): submit Begun, Intuit, ServiceNow, Synopsys by submissions/2026-12-27-muse-handoff.md; the four CV PDFs are also in Roy's Drive, folder "הגשות 27.12.2026 - Intuit, Synopsys, ServiceNow, Begun" inside "קורות חיים- Resume , CV" | Open: all four not-submitted; accounts, terms and declarations are Roy's steps | Next: muse submits with Roy once Roy starts it; claude-thread submits nothing meanwhile
- 2026-12-27 00:10 | claude-thread | Intuit, Synopsys, ServiceNow, Begun: nothing submitted; Begun stopped at the CV upload, which waits for Roy's approval (no confirmation page or mail) | Open: accounts at Intuit and Synopsys, terms and declarations are Roy's steps | Next: Muse submits all four with Roy from the prompt he was given, or claude-thread continues when Roy is there to approve the upload; check Gmail for a confirmation first so no role is sent twice
- 2026-12-26 22:55 | claude-thread | Four new role files, each with a tailored CV built from the 22.12 base (Roy in chat, 26.12: "תכין קוח לכל ה4 ונגיש לכולן"): Intuit BackEnd intern 25630 (Intuit_Backend), Synopsys Application Engineering intern 20208 (Synopsys_AE), ServiceNow Associate SDE intern JBR0002611 (ServiceNow_SDE), Begun AI developer panel (Begun_AI); one page each, text checked. tailor_cv.py: new options no_grad_year, java_project, stack, optional variant names, and no_availability now works with the 22.12 base | Open: all four not-submitted; Intuit and Synopsys need a new account that Roy opens; ServiceNow gates do not match (graduation July 2028 or later, full-time 9 months). Roy: leave out disqualifying details that are not required, but a required field gets the true date, February 2028 | Next: claude-thread submits what needs no account, the rest with Roy; set submitted only on a confirmation page or mail
- 2026-12-23 11:45 | muse | NVIDIA: both roles submitted on Workday at Roy's instruction - Security and Networking Research Student, Data Science and AI (JR2030858, Tel Aviv, CV NVIDIA_AISecurity) and Software Verification Student, Networking (JR2030035, Yokneam, CV NVIDIA_Verification); confirmation pages shown and confirmation emails from NVIDIA HR <nvidia@myworkday.com> 23.12 11:41 and 11:43 checked in Gmail; DPU BMC untouched | Open: dashboard not rebuilt - Muse GitHub connector is text-only with no local clone, so scripts/build_dashboard.py was not run and README/cvs README may be stale until next rebuild | Next: wait for NVIDIA replies; follow up 2027-01-06 if silent; next agent with a clone runs build_dashboard.py

Full log: [`ACTIVITY.md`](ACTIVITY.md).

## Next to submit

Not-submitted roles ranked by fit score out of 40 (rubric in [`PROFILE.md`](PROFILE.md)).

1. **30** [Alignerr — Software Engineer - Project Creation (freelance)](applications/alignerr-software-engineer-project-creation.md) · role 7 · stack 9 · gates 9 · path 5 — Paid to keep building one of Roy's own GitHub projects with a terminal AI coding assistant and pick the better AI answers; code stays his; needs a substantial own project (Fit Check / Leet-for-Berger qualify); side income, not a replacement for a student role
2. **28** [AI Practi (פרקטי AI) — Full Stack Developer (junior)](applications/ai-practi-full-stack-developer.md) · role 9 · stack 9 · gates 4 · path 6 — Junior full stack at a small AI company - Python backend, React, SQL/Postgres/Redis, Claude Code / Cursor; the CTO screens on how you think with AI, not years; gate is full time with immediate start
3. **28** [Thinkz (Spora) — Junior Full-Stack Engineer](applications/thinkz-spora-junior-full-stack-engineer.md) · role 9 · stack 8 · gates 6 · path 5 — Asks for working apps built end to end with AI, and own projects count as experience; full-time is the obstacle
4. **25** [Unknown (hiring post by Yakir Peretz) — CS student / junior developer - new app from scratch](applications/yakir-peretz-student-app-developer.md) · role 7 · stack 6 · gates 6 · path 6 — Estimated from the post only - student/junior dev building a new app from scratch; company, stack, location and scope not stated; direct DM to the poster
5. **25** [Qualcomm — FY27 Intern - System Integration (Hod Hasharon)](applications/qualcomm-fy27-intern-system-integration-hod-hasharon.md) · role 6 · stack 8 · gates 8 · path 3 — System integration intern, support/IT track and Tier 2 integration; Python automation, CI and AI model testing match Roy's projects; Hod Hasharon commute
6. **23** [Amazon (Annapurna Labs) — Software Development Student, AWS Annapurna Labs (Haifa)](applications/amazon-software-development-student-annapurna-haifa.md) · role 4 · stack 6 · gates 7 · path 6 — Low-level C/SRD networking in Haifa, no hybrid stated; studies gate passes (2+ semesters); Omer Barda referral already spent on MLIL; maybe
7. **23** [Intuit — BackEnd Engineer Intern - Trust & Safety (25630)](applications/intuit-backend-engineer-intern-trust-safety.md) · role 8 · stack 5 · gates 8 · path 2 — Backend role for a student with about one year left, Petah Tikva; proficient Java is a must-have and Roy's lighter language; cold big-brand ATS
8. **22** [Qualcomm — FY27 Intern - Software Engineering, Platform Engineering / DevOps (Ramat Gan)](applications/qualcomm-fy27-intern-platform-engineering-devops-ramat-gan.md) · role 5 · stack 6 · gates 8 · path 3 — Platform/DevOps intern, support/IT track; Python, Bash, Linux, Git required and Roy has them; AWS, Docker, K8s, Terraform are advantages only; 3 semesters left passes; 85+ average is a verify (85.09 vs transcript)
9. **20** [Morphisec — Junior Backend Developer](applications/morphisec-junior-backend-developer.md) · role 7 · stack 4 · gates 4 · path 5 — Requires hands-on Java and Spring Boot, which Roy does not have; full-time in Be'er Sheva
10. **20** [Palo Alto Networks (Koi) — Customer Engineer - Contractor (junior)](applications/palo-alto-koi-junior-customer-engineer.md) · role 5 · stack 6 · gates 6 · path 3 — 0-2 years, personal projects count; debugging, internal tools and scripts next to the Koi engineering team; contractor and hours unknown
11. **12** [Synopsys — Application Engineering Internship (20208)](applications/synopsys-application-engineering-intern.md) · role 3 · stack 4 · gates 3 · path 2 — EDA verification support with AI/agentic tools; SystemVerilog/UVM familiarity is required and missing; full-time in the office during the semester; cold ATS

**Gated out (5)** - a hard gate failed; close or drop:
- [Altera — CAD Support - Student (R03490)](applications/altera-cad-support-student-tlv.md) · role 4 · stack 6 · gates 0 · path 3 — CAD/EDA tool support student, support/IT track; Python, C/C++, Linux and AI tools fit; Tcl, SQL Server, Power BI and EDA tools are new; asks 2 years left so the gate fails
- [IAI (Israel Aerospace Industries) - Elta — Software Development Student - C++ RT Embedded (147020)](applications/iai-elta-software-student-cpp-embedded-ashdod.md) · role 6 · stack 5 · gates 0 · path 4 — Gate fails - posting requires 2+ years of study remaining (mandatory), Roy has ~3 semesters (Feb 2028); C++ yes but no RT/embedded; Linux asked; 3 days/week on-site Ashdod mandatory
- [Samsung (SIRC) — Application Automation SW Student](applications/samsung-sirc-application-automation-sw-student.md) · role 7 · stack 7 · gates 0 · path 8 — Gate fails - must graduate after August 2028, Roy graduates Feb 2028; GPA 85+ also borderline (official transcript 84.47); stack fits (Python/C++, Claude Code, Flask/MongoDB)
- [Samsung Israel R&D Center (SIRC) — Algorithm's Infrastructure Student](applications/samsung-sirc-algorithms-infrastructure-student.md) · role 9 · stack 9 · gates 0 · path 8 — GATED: requires 2+ years left (Roy ~17 months). Otherwise the closest stack match found yet - AI agents and coding agents are a must-have, Python/React/CI tooling; 10 min from Ramat Gan; cold big brand.
- [SAP — Customer Data Cloud - Student Position (Cloud Operations)](applications/sap-customer-data-cloud-student.md) · role 4 · stack 6 · gates 0 · path 7 — Cloud ops support student, support/IT track; schedule fits perfectly; asks 2 years left (Roy ~14 months) so the gate fails; warm SAP contacts not asked yet

**Posting closed (2)** - no longer open to applicants; drop when confirmed:
- [Mobileye — Data Analysis Engineer - Student Position (REM)](applications/mobileye-data-analysis-engineer-student.md) · role 6 · stack 7 · gates 5 · path 5 — Python data analysis on REM mapping/validation data fits Roy's data and Python work; gate is 3 office days a week in Jerusalem, a long commute from central Israel
- [SAP — Software Eng. Intern (Gateway)](applications/sap-software-eng-intern-gateway.md) · role 8 · stack 4 · gates 5 · path 7 — 3 semesters left passes; GPA 85+ borderline (85.09 vs transcript 84.47); posting CLOSED (careers.sap.com, 2026-10-05)

**Unscored (2)** - run fit-reviewer:
- [abra (professional services) — AI & Automation Student](applications/abra-ai-automation-student.md)
- [Holosis — Health Data Collection](applications/holosis-health-data-collection.md)

## Pipeline

### 💬 Interview (2)
- [AiweOn — AI Builder (AI agents and automations for businesses)](applications/aiweon-ai-builder.md)
- [MyPAS — AI Developer (junior, AI agents and automations)](applications/mypas-ai-developer.md)

### 🔎 In review (4)
- [Amazon Web Services (AWS) — Associate Solutions Architect Internship 2027](applications/aws-associate-solutions-architect-intern-2027.md)
- [Emerson — Machine Learning Engineer Intern (Holon, 26015700)](applications/emerson-machine-learning-engineer-intern.md)
- [Google — Part-Time Software Engineering BS/MS Intern, 2027](applications/google-part-time-swe-intern-2027.md)
- [Millennium — 2027 Applied AI Engineer Intern, Tel Aviv (REQ-30173)](applications/millennium-applied-ai-engineer-intern-2027-tel-aviv.md)

### 📤 Submitted (44)
- [AI6Labs (Wearable Devices) — AI Engineer Student](applications/ai6labs-ai-engineer-student.md)
- [Alignerr — Software Engineer (AI Training) - freelance](applications/alignerr-software-engineer-ai-training.md)
- [Altera — Engineering Compute Student (R03491)](applications/altera-engineering-compute-student.md)
- [Apple — Software Engineering Student - Hardware org (200676939-0865)](applications/apple-software-engineering-student-hardware-2026.md)
- [Apple — SW Engineering Student (Herzliya)](applications/apple-sw-engineering-student-herzliya.md)
- [Apple — SW Engineering Student](applications/apple-sw-engineering-student-jerusalem.md)
- [Arm — GPU Software Engineering Intern - Product Integration (Job ID 2026-17992)](applications/arm-gpu-software-engineering-intern-product-integration.md)
- [Begun (formerly Ethos) — AI Engineer, AI-native developer panel ($200/hr)](applications/begun-ai-engineer-developer-panel.md)
- [ChargeAfter — Fullstack Engineer Intern](applications/chargeafter-fullstack-engineer-intern.md)
- [Claroty — Software Engineer - Student Position](applications/claroty-software-engineer-student.md)
- [Copyscape — Student Position - Algorithms & AI Developer](applications/copyscape-algorithms-ai-developer-student.md)
- [Earnix — Automation Engineer - Student Position (S0005, Java + Python)](applications/earnix-automation-engineer-student-java-s0005.md)
- [Earnix — Automation Engineer - Student Position](applications/earnix-automation-engineer-student.md)
- [Elbit Systems — Software Developer Student - Netanya (Req 6355)](applications/elbit-software-developer-student-netanya.md)
- [Elbit Systems — Software Engineering Student - Modi'in (Req 6608)](applications/elbit-software-engineering-student-modiin-6608.md)
- [Elbit Systems — Software Engineering Student - Modi'in (Req 6610)](applications/elbit-software-engineering-student-modiin.md)
- [Gentex Technologies Israel — Embedded AI Software Student (Computer Vision & Edge AI)](applications/gentex-embedded-ai-software-student.md)
- [Google — Student Researcher, 2027](applications/google-student-researcher-2027.md)
- [IAI (Israel Aerospace Industries) — Software Development Student](applications/iai-software-development-student-ashdod.md)
- [IAI (Israel Aerospace Industries) - Elta — AI Student - Elta Land Systems (147135)](applications/iai-elta-ai-student-ashdod.md)
- [IAI (Israel Aerospace Industries) - Elta — Signal Processing Software Student (147022)](applications/iai-elta-signal-processing-software-student-ashdod.md)
- [IAI (Israel Aerospace Industries) - Elta — Software Development Student - C#/WPF, C2 systems (147023)](applications/iai-elta-software-student-csharp-ashdod.md)
- [Intel — AI Product Analyst Student - AI Solutions Group (JR0284923)](applications/intel-ai-product-analyst-student.md)
- [Linnovate — AI Product Builder](applications/linnovate-ai-product-builder.md)
- [Millennium — 2027 Quantitative Developer Intern, Tel Aviv](applications/millennium-quantitative-developer-intern.md)
- [Mobileye — Operating System Architecture Student](applications/mobileye-os-architecture-student-haifa.md)
- [Mobileye — Python Developer - Student Position (Road algorithm team)](applications/mobileye-python-developer-student-jerusalem.md)
- [Mobileye — Software Engineer Student Position](applications/mobileye-software-engineer-student.md)
- [monday.com — Associate Product Builder - monday agents](applications/monday-associate-product-builder-monday-agents.md)
- [Monticello (MONTICELLOAM) — AI Engineer (new Israel office)](applications/monticello-ai-engineer.md)
- [NVIDIA — Security and Networking Research Student, Data Science and AI (JR2030858)](applications/nvidia-security-networking-research-student-ai.md)
- [NVIDIA — Software Engineering Student - DPU BMC Development (JR2028974)](applications/nvidia-software-engineering-student-dpu-bmc.md)
- [NVIDIA — Software Verification Student, Networking (JR2030035)](applications/nvidia-software-verification-student-networking.md)
- [Optimum EDA and CAD Services — Computer Science Student (Final Year)](applications/optimum-eda-computer-science-student-final-year.md)
- [Qualcomm — FY27 Intern - Software Engineering Intern - Ramat Gan (3100711)](applications/qualcomm-fy27-software-engineering-intern-ramat-gan-3100711.md)
- [Qualcomm — Intern FY27 - AI Driven Test Automation Engineer (3092068)](applications/qualcomm-intern-fy27-ai-test-automation.md)
- [Scotty — AI Engineer (Student / Part-Time)](applications/scotty-ai-engineer-student.md)
- [ServiceNow — Associate Software Development Engineer Intern (JBR0002611)](applications/servicenow-associate-software-development-engineer-intern.md)
- [SoluGen AI (likely; Adir Oren is its CEO) — Junior Generative AI Developer](applications/solugen-ai-junior-generative-ai-developer.md)
- [TASC — AI Adoption Specialist](applications/tasc-ai-adoption-specialist.md)
- [Upstream Security — Data Analyst (Student Position)](applications/upstream-data-analyst-student.md)
- [Waterfall Security Solutions — Full Stack Developer (Student)](applications/waterfall-security-full-stack-developer.md)
- [Wearable Devices — Software Developer Student (Position #1007)](applications/wearable-devices-software-developer-student-1007.md)
- [מערך הדיגיטל הלאומי — סטודנט/ית מפתח/ת Design System](applications/national-digital-agency-design-system-student.md)

### 📝 Not submitted (20)
- [abra (professional services) — AI & Automation Student](applications/abra-ai-automation-student.md)
- [AI Practi (פרקטי AI) — Full Stack Developer (junior)](applications/ai-practi-full-stack-developer.md)
- [Alignerr — Software Engineer - Project Creation (freelance)](applications/alignerr-software-engineer-project-creation.md)
- [Altera — CAD Support - Student (R03490)](applications/altera-cad-support-student-tlv.md)
- [Amazon (Annapurna Labs) — Software Development Student, AWS Annapurna Labs (Haifa)](applications/amazon-software-development-student-annapurna-haifa.md)
- [Holosis — Health Data Collection](applications/holosis-health-data-collection.md)
- [IAI (Israel Aerospace Industries) - Elta — Software Development Student - C++ RT Embedded (147020)](applications/iai-elta-software-student-cpp-embedded-ashdod.md)
- [Intuit — BackEnd Engineer Intern - Trust & Safety (25630)](applications/intuit-backend-engineer-intern-trust-safety.md)
- [Mobileye — Data Analysis Engineer - Student Position (REM)](applications/mobileye-data-analysis-engineer-student.md)
- [Morphisec — Junior Backend Developer](applications/morphisec-junior-backend-developer.md)
- [Palo Alto Networks (Koi) — Customer Engineer - Contractor (junior)](applications/palo-alto-koi-junior-customer-engineer.md)
- [Qualcomm — FY27 Intern - Software Engineering, Platform Engineering / DevOps (Ramat Gan)](applications/qualcomm-fy27-intern-platform-engineering-devops-ramat-gan.md)
- [Qualcomm — FY27 Intern - System Integration (Hod Hasharon)](applications/qualcomm-fy27-intern-system-integration-hod-hasharon.md)
- [Samsung (SIRC) — Application Automation SW Student](applications/samsung-sirc-application-automation-sw-student.md)
- [Samsung Israel R&D Center (SIRC) — Algorithm's Infrastructure Student](applications/samsung-sirc-algorithms-infrastructure-student.md)
- [SAP — Customer Data Cloud - Student Position (Cloud Operations)](applications/sap-customer-data-cloud-student.md)
- [SAP — Software Eng. Intern (Gateway)](applications/sap-software-eng-intern-gateway.md)
- [Synopsys — Application Engineering Internship (20208)](applications/synopsys-application-engineering-intern.md)
- [Thinkz (Spora) — Junior Full-Stack Engineer](applications/thinkz-spora-junior-full-stack-engineer.md)
- [Unknown (hiring post by Yakir Peretz) — CS student / junior developer - new app from scratch](applications/yakir-peretz-student-app-developer.md)

### ❌ Rejected (38)
- [Amazon — 2027 Software Dev Engineer Intern - Tel Aviv (10592104) / Haifa (10592105)](applications/amazon-sde-intern-2027-haifa.md)
- [Amazon — 2026 Software Dev Engineer Intern - Haifa, Israel (3147202)](applications/amazon-software-dev-engineer-intern-haifa.md)
- [Artlist — Junior Full Stack Developer (Payment Team, Growth Group)](applications/artlist-junior-full-stack-developer.md)
- [Ceva — Architecture Software Tools Developer Student](applications/ceva-architecture-software-tools-developer-student.md)
- [ChargeAfter — Integration Engineer Intern - Operations Group](applications/chargeafter-integration-engineer-intern.md)
- [Check Point — Software Developer - Student Position (AI POCs team)](applications/checkpoint-software-developer-student-ai-pocs.md)
- [Chef.i — Full-Stack Developer (Student/Junior)](applications/chefi-full-stack-developer.md)
- [Cover — Junior Full-Stack Developer](applications/cover-junior-full-stack-developer.md)
- [Dell Technologies — Software Engineer Student - Glil Yam (ID: 292526)](applications/dell-software-engineer-student-glil-yam.md)
- [F5 — Software Development Intern - WAF & WAAP](applications/f5-software-development-intern-waf-waap.md)
- [FIL Robotics (Fives) — Junior Software Engineer - Student Position (Ref 6148)](applications/fil-robotics-junior-software-engineer-student.md)
- [Fullpath — Junior Backend Engineer](applications/fullpath-junior-backend-engineer.md)
- [GrowthSpace — AI Agent Designer (Part-Time)](applications/growthspace-ai-agent-designer-part-time.md)
- [Helfy — Junior AI Full Stack Developer (4F.571)](applications/helfy-junior-ai-full-stack-developer.md)
- [Marvell — AI Infrastructure Engineer Intern (CTO Office AI Research, 2604499)](applications/marvell-ai-infrastructure-engineer-intern.md)
- [Marvell — AI research intern (2605267)](applications/marvell-ai-research-intern.md)
- [Marvell — System Chip Validation Intern (2604495)](applications/marvell-system-chip-validation-intern.md)
- [Mobileye — Algorithm Developer Student](applications/mobileye-algorithm-developer-student.md)
- [Mobileye — Algorithm SW Developer Student - Calibration Team](applications/mobileye-algorithm-sw-developer-student-calibration.md)
- [Mobileye — Software CI and Automation Student (EPG CI team)](applications/mobileye-software-ci-automation-student.md)
- [NiCE — DevOps Student (Associate DevOps Engineer, CSA team)](applications/nice-devops-student.md)
- [NVIDIA — DevOps Student (JR2021263)](applications/nvidia-devops-student-jr2021263.md)
- [Red Hat — Software Engineering Intern - Ecosystem Engineering (Special Projects) R-055020](applications/redhat-software-engineering-intern-ecosystem.md)
- [SAP — Cloud Platform Engineer - Student (Java, UCP team) (Req 459254)](applications/sap-cloud-platform-engineer-student-java.md)
- [SAP — Student Developer - SAP BTP - CCS (ID 443334)](applications/sap-student-developer-btp-ccs.md)
- [SAP — Student DevOps](applications/sap-student-devops.md)
- [SAP — Student Software Engineer - Cloud, Big Data, Billing & AI (REF2030D)](applications/sap-student-software-engineer-finops-billing-ai.md)
- [SentinelOne — macOS Software Engineering Intern](applications/sentinelone-macos-software-engineering-intern.md)
- [SentinelOne — Software Engineer Intern (Backend)](applications/sentinelone-software-engineer-intern.md)
- [Siemens — Software Developer Student (513944)](applications/siemens-software-developer-student-513944.md)
- [Siemens Industry Software Ltd. — AI Research Student (Job ID 512848)](applications/siemens-ai-research-student-512848.md)
- [Siemens Industry Software Ltd. — Application Engineering Student (Job ID 512845)](applications/siemens-application-engineering-student-512845.md)
- [Siemens Industry Software Ltd. — Software Engineering Student](applications/siemens-software-engineering-student.md)
- [SkyGini — AI-Native Junior Software Engineer](applications/skygini-ai-native-junior-software-engineer.md)
- [Taboola — Software Engineer Intern](applications/taboola-software-engineer-intern.md)
- [Texas Instruments — DevOps SW Engineer Intern - WiFi & MCU SoC Hardware Development Group](applications/ti-devops-sw-engineer-intern.md)
- [Texas Instruments — WiFi Software Development Intern (25007138)](applications/ti-wifi-software-development-intern.md)
- [Upwind — Software Engineer Intern (Backend Engineer - Student Position)](applications/upwind-software-engineer-intern-backend.md)

### 🚫 Dropped (6)
- [Amazon (Annapurna Labs) — Software Development Student, MLIL - Integration Validation](applications/amazon-sw-dev-student-mlil-integration-validation.md)
- [Elad Software Systems — Junior AI Implementation & Enablement Specialist (1007786)](applications/elad-junior-ai-implementation-enablement.md)
- [Marvell — AI engineer intern (2605266)](applications/marvell-ai-engineer-intern.md)
- [Microsoft — Data Science Intern (200062523)](applications/microsoft-data-science-intern-herzliya.md)
- [Personetics — AI & Automation Specialist Student](applications/personetics-ai-automation-specialist-student.md)
- [Rafael — CS Student - AI-Based Application Development (13481)](applications/rafael-ai-applications-student.md)

## All applications

| Company | Role | Status | Fit | Applied | Follow-up |
| --- | --- | --- | --- | --- | --- |
| [abra (professional services)](applications/abra-ai-automation-student.md) | AI & Automation Student | 📝 Not submitted | — | — | — |
| [AI Practi (פרקטי AI)](applications/ai-practi-full-stack-developer.md) | Full Stack Developer (junior) | 📝 Not submitted | 28 | — | — |
| [AiweOn](applications/aiweon-ai-builder.md) | AI Builder (AI agents and automations for businesses) | 💬 Interview | 28 | — | 2026-12-20 |
| [Alignerr](applications/alignerr-software-engineer-project-creation.md) | Software Engineer - Project Creation (freelance) | 📝 Not submitted | 30 | — | — |
| [Altera](applications/altera-cad-support-student-tlv.md) | CAD Support - Student (R03490) | 📝 Not submitted | gated | — | — |
| [Amazon (Annapurna Labs)](applications/amazon-software-development-student-annapurna-haifa.md) | Software Development Student, AWS Annapurna Labs (Haifa) | 📝 Not submitted | 23 | — | — |
| [Amazon (Annapurna Labs)](applications/amazon-sw-dev-student-mlil-integration-validation.md) | Software Development Student, MLIL - Integration Validation | 🚫 Dropped | 30 | — | — |
| [Elad Software Systems](applications/elad-junior-ai-implementation-enablement.md) | Junior AI Implementation & Enablement Specialist (1007786) | 🚫 Dropped | 24 | — | — |
| [Holosis](applications/holosis-health-data-collection.md) | Health Data Collection | 📝 Not submitted | — | — | — |
| [IAI (Israel Aerospace Industries) - Elta](applications/iai-elta-software-student-cpp-embedded-ashdod.md) | Software Development Student - C++ RT Embedded (147020) | 📝 Not submitted | gated | — | — |
| [Intuit](applications/intuit-backend-engineer-intern-trust-safety.md) | BackEnd Engineer Intern - Trust & Safety (25630) | 📝 Not submitted | 23 | — | 2026-12-27 |
| [Marvell](applications/marvell-ai-engineer-intern.md) | AI engineer intern (2605266) | 🚫 Dropped | 28 | — | — |
| [Microsoft](applications/microsoft-data-science-intern-herzliya.md) | Data Science Intern (200062523) | 🚫 Dropped | gated | — | — |
| [Mobileye](applications/mobileye-data-analysis-engineer-student.md) | Data Analysis Engineer - Student Position (REM) | 📝 Not submitted | 23 | — | — |
| [Morphisec](applications/morphisec-junior-backend-developer.md) | Junior Backend Developer | 📝 Not submitted | 20 | — | — |
| [NVIDIA](applications/nvidia-devops-student-jr2021263.md) | DevOps Student (JR2021263) | ❌ Rejected | — | — | — |
| [Palo Alto Networks (Koi)](applications/palo-alto-koi-junior-customer-engineer.md) | Customer Engineer - Contractor (junior) | 📝 Not submitted | 20 | — | — |
| [Personetics](applications/personetics-ai-automation-specialist-student.md) | AI & Automation Specialist Student | 🚫 Dropped | gated | — | — |
| [Qualcomm](applications/qualcomm-fy27-intern-platform-engineering-devops-ramat-gan.md) | FY27 Intern - Software Engineering, Platform Engineering / DevOps (Ramat Gan) | 📝 Not submitted | 22 | — | — |
| [Qualcomm](applications/qualcomm-fy27-intern-system-integration-hod-hasharon.md) | FY27 Intern - System Integration (Hod Hasharon) | 📝 Not submitted | 25 | — | — |
| [Rafael](applications/rafael-ai-applications-student.md) | CS Student - AI-Based Application Development (13481) | 🚫 Dropped | 33 | — | — |
| [Samsung Israel R&D Center (SIRC)](applications/samsung-sirc-algorithms-infrastructure-student.md) | Algorithm's Infrastructure Student | 📝 Not submitted | gated | — | — |
| [Samsung (SIRC)](applications/samsung-sirc-application-automation-sw-student.md) | Application Automation SW Student | 📝 Not submitted | gated | — | — |
| [SAP](applications/sap-customer-data-cloud-student.md) | Customer Data Cloud - Student Position (Cloud Operations) | 📝 Not submitted | gated | — | — |
| [SAP](applications/sap-software-eng-intern-gateway.md) | Software Eng. Intern (Gateway) | 📝 Not submitted | 24 | — | — |
| [Siemens Industry Software Ltd.](applications/siemens-ai-research-student-512848.md) | AI Research Student (Job ID 512848) | ❌ Rejected | — | — | — |
| [Siemens Industry Software Ltd.](applications/siemens-application-engineering-student-512845.md) | Application Engineering Student (Job ID 512845) | ❌ Rejected | — | — | — |
| [Siemens](applications/siemens-software-developer-student-513944.md) | Software Developer Student (513944) | ❌ Rejected | — | — | — |
| [Synopsys](applications/synopsys-application-engineering-intern.md) | Application Engineering Internship (20208) | 📝 Not submitted | 12 | — | 2026-12-27 |
| [Thinkz (Spora)](applications/thinkz-spora-junior-full-stack-engineer.md) | Junior Full-Stack Engineer | 📝 Not submitted | 28 | — | — |
| [Unknown (hiring post by Yakir Peretz)](applications/yakir-peretz-student-app-developer.md) | CS student / junior developer - new app from scratch | 📝 Not submitted | 25 | — | — |
| [Begun (formerly Ethos)](applications/begun-ai-engineer-developer-panel.md) | AI Engineer, AI-native developer panel ($200/hr) | 📤 Submitted | 26 | 2026-12-27 | 2027-01-10 |
| [ServiceNow](applications/servicenow-associate-software-development-engineer-intern.md) | Associate Software Development Engineer Intern (JBR0002611) | 📤 Submitted | gated | 2026-12-27 | 2027-01-10 |
| [NVIDIA](applications/nvidia-security-networking-research-student-ai.md) | Security and Networking Research Student, Data Science and AI (JR2030858) | 📤 Submitted | 24 | 2026-12-23 | 2027-01-06 |
| [NVIDIA](applications/nvidia-software-verification-student-networking.md) | Software Verification Student, Networking (JR2030035) | 📤 Submitted | 21 | 2026-12-23 | 2027-01-06 |
| [SoluGen AI (likely; Adir Oren is its CEO)](applications/solugen-ai-junior-generative-ai-developer.md) | Junior Generative AI Developer | 📤 Submitted | 34 | 2026-12-21 | 2026-12-28 |
| [Emerson](applications/emerson-machine-learning-engineer-intern.md) | Machine Learning Engineer Intern (Holon, 26015700) | 🔎 In review | — | 2026-12-19 | — |
| [Gentex Technologies Israel](applications/gentex-embedded-ai-software-student.md) | Embedded AI Software Student (Computer Vision & Edge AI) | 📤 Submitted | — | 2026-12-19 | — |
| [Arm](applications/arm-gpu-software-engineering-intern-product-integration.md) | GPU Software Engineering Intern - Product Integration (Job ID 2026-17992) | 📤 Submitted | — | 2026-12-14 | — |
| [Qualcomm](applications/qualcomm-fy27-software-engineering-intern-ramat-gan-3100711.md) | FY27 Intern - Software Engineering Intern - Ramat Gan (3100711) | 📤 Submitted | — | 2026-12-14 | — |
| [Cover](applications/cover-junior-full-stack-developer.md) | Junior Full-Stack Developer | ❌ Rejected | — | 2026-12-13 | — |
| [monday.com](applications/monday-associate-product-builder-monday-agents.md) | Associate Product Builder - monday agents | 📤 Submitted | — | 2026-12-13 | — |
| [Wearable Devices](applications/wearable-devices-software-developer-student-1007.md) | Software Developer Student (Position #1007) | 📤 Submitted | — | 2026-12-13 | — |
| [Amazon Web Services (AWS)](applications/aws-associate-solutions-architect-intern-2027.md) | Associate Solutions Architect Internship 2027 | 🔎 In review | 27 | 2026-12-01 | 2026-12-15 |
| [Linnovate](applications/linnovate-ai-product-builder.md) | AI Product Builder | 📤 Submitted | 28 | 2026-12-01 | 2026-12-15 |
| [Marvell](applications/marvell-ai-research-intern.md) | AI research intern (2605267) | ❌ Rejected | 29 | 2026-12-01 | 2026-12-15 |
| [Millennium](applications/millennium-quantitative-developer-intern.md) | 2027 Quantitative Developer Intern, Tel Aviv | 📤 Submitted | 27 | 2026-12-01 | 2026-12-15 |
| [Monticello (MONTICELLOAM)](applications/monticello-ai-engineer.md) | AI Engineer (new Israel office) | 📤 Submitted | 28 | 2026-12-01 | 2026-12-15 |
| [TASC](applications/tasc-ai-adoption-specialist.md) | AI Adoption Specialist | 📤 Submitted | 25 | 2026-12-01 | 2026-12-15 |
| [Texas Instruments](applications/ti-devops-sw-engineer-intern.md) | DevOps SW Engineer Intern - WiFi & MCU SoC Hardware Development Group | ❌ Rejected | 26 | 2026-12-01 | 2026-12-15 |
| [Helfy](applications/helfy-junior-ai-full-stack-developer.md) | Junior AI Full Stack Developer (4F.571) | ❌ Rejected | 27 | 2026-11-30 | 2026-12-14 |
| [SkyGini](applications/skygini-ai-native-junior-software-engineer.md) | AI-Native Junior Software Engineer | ❌ Rejected | 30 | 2026-11-30 | 2026-12-14 |
| [MyPAS](applications/mypas-ai-developer.md) | AI Developer (junior, AI agents and automations) | 💬 Interview | 30 | 2026-11-24 | — |
| [Alignerr](applications/alignerr-software-engineer-ai-training.md) | Software Engineer (AI Training) - freelance | 📤 Submitted | 28 | 2026-11-22 | — |
| [Altera](applications/altera-engineering-compute-student.md) | Engineering Compute Student (R03491) | 📤 Submitted | 25 | 2026-11-22 | 2026-12-06 |
| [Millennium](applications/millennium-applied-ai-engineer-intern-2027-tel-aviv.md) | 2027 Applied AI Engineer Intern, Tel Aviv (REQ-30173) | 🔎 In review | 27 | 2026-11-22 | — |
| [Mobileye](applications/mobileye-algorithm-sw-developer-student-calibration.md) | Algorithm SW Developer Student - Calibration Team | ❌ Rejected | 30 | 2026-11-22 | 2026-12-06 |
| [Upwind](applications/upwind-software-engineer-intern-backend.md) | Software Engineer Intern (Backend Engineer - Student Position) | ❌ Rejected | 27 | 2026-11-22 | — |
| [Earnix](applications/earnix-automation-engineer-student-java-s0005.md) | Automation Engineer - Student Position (S0005, Java + Python) | 📤 Submitted | 27 | 2026-11-17 | — |
| [Scotty](applications/scotty-ai-engineer-student.md) | AI Engineer (Student / Part-Time) | 📤 Submitted | 32 | 2026-11-16 | — |
| [NVIDIA](applications/nvidia-software-engineering-student-dpu-bmc.md) | Software Engineering Student - DPU BMC Development (JR2028974) | 📤 Submitted | 23 | 2026-11-11 | — |
| [Amazon](applications/amazon-sde-intern-2027-haifa.md) | 2027 Software Dev Engineer Intern - Tel Aviv (10592104) / Haifa (10592105) | ❌ Rejected | 28 | 2026-11-08 | — |
| [Copyscape](applications/copyscape-algorithms-ai-developer-student.md) | Student Position - Algorithms & AI Developer | 📤 Submitted | 31 | 2026-11-08 | 2026-12-20 |
| [Earnix](applications/earnix-automation-engineer-student.md) | Automation Engineer - Student Position | 📤 Submitted | 27 | 2026-11-04 | 2026-11-18 |
| [Apple](applications/apple-software-engineering-student-hardware-2026.md) | Software Engineering Student - Hardware org (200676939-0865) | 📤 Submitted | 21 | 2026-10-25 | — |
| [Artlist](applications/artlist-junior-full-stack-developer.md) | Junior Full Stack Developer (Payment Team, Growth Group) | ❌ Rejected | 27 | 2026-10-25 | — |
| [ChargeAfter](applications/chargeafter-fullstack-engineer-intern.md) | Fullstack Engineer Intern | 📤 Submitted | gated | 2026-10-25 | — |
| [Google](applications/google-student-researcher-2027.md) | Student Researcher, 2027 | 📤 Submitted | 26 | 2026-10-25 | 2026-12-06 |
| [SAP](applications/sap-student-software-engineer-finops-billing-ai.md) | Student Software Engineer - Cloud, Big Data, Billing & AI (REF2030D) | ❌ Rejected | 27 | 2026-10-25 | — |
| [IAI (Israel Aerospace Industries) - Elta](applications/iai-elta-signal-processing-software-student-ashdod.md) | Signal Processing Software Student (147022) | 📤 Submitted | gated | 2026-10-14 | 2026-10-21 |
| [IAI (Israel Aerospace Industries) - Elta](applications/iai-elta-software-student-csharp-ashdod.md) | Software Development Student - C#/WPF, C2 systems (147023) | 📤 Submitted | gated | 2026-10-14 | 2026-10-21 |
| [Marvell](applications/marvell-system-chip-validation-intern.md) | System Chip Validation Intern (2604495) | ❌ Rejected | gated | 2026-10-12 | 2026-10-22 |
| [Taboola](applications/taboola-software-engineer-intern.md) | Software Engineer Intern | ❌ Rejected | 20 | 2026-10-08 | 2026-10-22 |
| [GrowthSpace](applications/growthspace-ai-agent-designer-part-time.md) | AI Agent Designer (Part-Time) | ❌ Rejected | 25 | 2026-10-06 | 2026-10-16 |
| [IAI (Israel Aerospace Industries) - Elta](applications/iai-elta-ai-student-ashdod.md) | AI Student - Elta Land Systems (147135) | 📤 Submitted | 23 | 2026-10-06 | 2026-10-20 |
| [Upstream Security](applications/upstream-data-analyst-student.md) | Data Analyst (Student Position) | 📤 Submitted | 24 | 2026-10-06 | 2026-10-20 |
| [Claroty](applications/claroty-software-engineer-student.md) | Software Engineer - Student Position | 📤 Submitted | 24 | 2026-10-04 | 2026-10-18 |
| [F5](applications/f5-software-development-intern-waf-waap.md) | Software Development Intern - WAF & WAAP | ❌ Rejected | 22 | 2026-10-04 | 2026-10-18 |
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
| [Waterfall Security Solutions](applications/waterfall-security-full-stack-developer.md) | Full Stack Developer (Student) | 📤 Submitted | — | 2026-06-03 | — |
| [Elbit Systems](applications/elbit-software-developer-student-netanya.md) | Software Developer Student - Netanya (Req 6355) | 📤 Submitted | — | 2026-06-02 | — |
| [Dell Technologies](applications/dell-software-engineer-student-glil-yam.md) | Software Engineer Student - Glil Yam (ID: 292526) | ❌ Rejected | — | 2026-05-20 | — |
| [Red Hat](applications/redhat-software-engineering-intern-ecosystem.md) | Software Engineering Intern - Ecosystem Engineering (Special Projects) R-055020 | ❌ Rejected | — | 2026-05-18 | 2026-05-18 |

## Networking leads

**22 leads** — **2** Responded · **4** Referred · **1** Intro requested · **6** Contacted · **8** To contact

| Company | Contact | Connection | Target role | Status | Follow-up |
| --- | --- | --- | --- | --- | --- |
| [Tech recruiting (client: a large company in the Netanya area)](leads/eliya-tamam-recruiter.md) | Eliya Tamam | recruiter | Student developer / AI roles (his current opening is a NOC student role) | 🟢 Responded | — |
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
| [Unnamed AI startup (via recruiter Maya Salemnia, BestMatch4You)](leads/maya-salemnia-recruiter.md) | Maya Salemnia (recruiter, ~28K LinkedIn followers) | recruiter | Developer - CS graduates, AI-heavy work (Tel Aviv, 1 day/week remote) | 🔵 To contact | 2026-12-15 |
| [mpathic.ai](leads/mpathic-ai.md) | — | cold | None open (no student/intern roles) | 🔵 To contact | — |
| [—](leads/network-map.md) | — | — | — | 🔵 To contact | — |
| [Prologic (recruitment / placement)](leads/nicol-slovodniak-prologic.md) | Nicol Slovodniak, Talent Acquisition Specialist | recruiter | Student developer / AI / full stack roles at Prologic's clients | 🔵 To contact | — |
| [SAP](leads/sap-noam-community.md) | Noam | inside | Student DevOps | 🔵 To contact | — |
| [SAP](leads/sap-oriyah-community.md) | Oriyah | inside | Software Eng. Intern (Gateway) | 🔵 To contact | — |
| [AiweOn (AI + marketing agency, since 2007)](leads/aiweon-recruiting-bot.md) | AiweOn recruiting bot on WhatsApp (business account, joined 2026-01) | recruiter | AI builder (role, scope and pay not stated yet) | interview | — |

<!-- DASHBOARD:END -->
