# GRADE 12 — COMPUTER SYSTEMS SERVICING (CSS NC II)
## Term 3 Examination — COC 3 Focus: Set-Up Computer Servers (SUCS)
### PISA-Like Format: Scenario Units with Clustered Items

| | |
|---|---|
| School | ______________________________ |
| Subject | Computer Systems Servicing NC II — Grade 12 |
| Term | Term 3 |
| COC Focus | COC 3 — Set-Up Computer Servers (TESDA TR Unit ELC724333) |
| Coverage | Weeks 7–11 |
| Items | 60 items in 10 units (44 multiple choice · 8 complex multiple choice · 8 constructed response) |
| Time | 90 minutes |
| Section | ______________________________ |
| Teacher | ______________________________ |

---

## TABLE OF SPECIFICATIONS (TOS)

| Week / Lesson (Units) | LOTS — Remembering & Understanding (36) | MOTS — Applying & Analyzing (18) | HOTS — Evaluating & Creating (6) | Total |
|---|---|---|---|---|
| Week 7 — Server installation and normal functions (Units 1–2) | Unit 1: 1, 2, 3, 4, 5, 6 · Unit 2: 7, 8 (8) | Unit 2: 9, 10, 11 (3) | Unit 2: 12 (1) | 12 |
| Week 8 — Setting up user access, TR Element 1 (Units 3–4) | Unit 3: 13, 14, 15, 16, 17, 18 · Unit 4: 19 (7) | Unit 4: 20, 21, 22, 23 (4) | Unit 4: 24 (1) | 12 |
| Week 9 — Network services I: AD DS, DNS, DHCP, TR Element 2 (Units 5–6) | Unit 5: 25, 26, 27, 28, 29, 30 · Unit 6: 31 (7) | Unit 6: 32, 33, 34, 35 (4) | Unit 6: 36 (1) | 12 |
| Week 10 — Network services II: file, print, web, remote access, TR Element 2 (Units 7–8) | Unit 7: 37, 38, 39, 40, 41, 42, 43 (7) | Unit 8: 44, 45, 46, 47 (4) | Unit 8: 48 (1) | 12 |
| Week 11 — Testing, documentation and pre-deployment, TR Element 3 (Units 9–10) | Unit 9: 49, 50, 51, 52, 53, 54 · Unit 10: 55 (7) | Unit 10: 56, 57, 58 (3) | Unit 10: 59, 60 (2) | 12 |
| **TOTAL** | **36** | **18** | **6** | **60** |

**Recount (verified after writing): LOTS = 8 + 7 + 7 + 7 + 7 = 36 · MOTS = 3 + 4 + 4 + 4 + 3 = 18 · HOTS = 1 + 1 + 1 + 1 + 2 = 6 · Total = 60 items, 12 per week. Split = 60-30-10 ✓**
**Format recount: standard MC = 44 items · complex MC (True/False sets) = items 2, 4, 16, 29, 31, 41, 52, 54 (8) · constructed response = items 11, 23, 34, 35, 47, 56, 57, 60 (8). Total = 60 ✓**

---

**Directions:** This test is organized into units. Each unit presents a real work situation, sometimes with a table. Read the situation first, then answer the items under it using the facts given.
- **Multiple choice:** choose the letter of the BEST answer.
- **Complex multiple choice:** judge EACH statement — write True or False for every row.
- **Constructed response:** write a short answer (1–3 sentences, or complete the configuration line). Answers are scored with the guide in the teacher's key.

---

# WEEK 7 — Server Installation and Normal Functions

## UNIT 1 — Installation Day at the Computer Laboratory

The school received a new server for the computer laboratory. Marites, the laboratory technician, installed a server Network Operating System (Windows Server) on it. Before configuring anything, she recorded her post-installation observations:

| Check | Observation |
|---|---|
| Boot sequence | Completed; no errors shown |
| Network cable | Connected to the switch |
| Communication test to other computers | No reply received |
| Required add-on module | Older version installed |

**Item 1.** In this unit, NOS stands for —
A. Network Online Service
B. Network Operating System
C. New Operating Software
D. Network Output System

**Item 2.** *(Complex multiple choice)* Judge each statement about a server NOS. Write **True** or **False** for each.
a. A server NOS can manage resources and services for many client computers. _____
b. A server NOS can run only on a single desktop computer. _____
c. A server NOS can provide services such as file sharing and user logon. _____
d. A server NOS cannot support user accounts. _____

**Item 3.** Under TESDA TR criterion 2.1, what must Marites check about the server before any role or service is configured?
A. Its normal functions
B. The clients' desktop wallpapers
C. The printer's ink level
D. The users' password list

**Item 4.** *(Complex multiple choice)* Judge each statement about the server's normal functions. Write **True** or **False** for each.
a. Normal functions include booting completely with no errors. _____
b. Normal functions include being able to communicate with other devices on the network. _____
c. A server that receives no reply from other computers has passed the connectivity check. _____
d. Roles may be configured before the normal functions are checked. _____

**Item 5.** Based on Marites' checklist, which observation shows that the connectivity part of the normal-functions check has NOT yet passed?
A. Boot sequence completed with no errors shown
B. Communication test to other computers received no reply
C. Network cable connected to the switch
D. Required add-on module is an older version

**Item 6.** What should be done about the required add-on module in the checklist?
A. It must be installed or updated following NOS procedures
B. It may be downloaded from any free website available
C. It should be installed only after users start complaining
D. It should be skipped so configuration finishes faster

## UNIT 2 — Two Technicians, One Server

Rico, another technician, installed the same server operating system on a second server. He immediately began configuring Active Directory Domain Services. During a restart, a boot error appeared. The same error had actually appeared right after installation, but Rico ignored it and continued. His supervisor, Ana, told him to stop and review his procedure.

**Item 7.** "No error on the boot sequence," one of the normal-function checks, means —
A. the server case is free of dust
B. the server starts up completely without boot errors
C. an antivirus scan has finished
D. all user folders are already created

**Item 8.** Immediately after installing a server operating system, the administrator should FIRST verify that —
A. IIS is already hosting a website
B. the server boots without errors and can connect to the network
C. every user already has a personal folder
D. the DHCP scope is already full

**Item 9.** What should Rico have done before he started configuring Active Directory?
A. Created the user folders so clients could log in
B. Installed more roles to cover the error
C. Checked the server's normal functions, as required before any role configuration
D. Shared a folder so clients could test the server

**Item 10.** Suppose instead that Rico's server boots cleanly but cannot reach any other computer, and he wants to start configuring the DHCP service. What is the best action?
A. Fix the connectivity problem first, because normal functions must be confirmed before role configuration
B. Configure DHCP anyway since the server itself is running
C. Install IIS while waiting for the network to fix itself
D. Proceed to writing the pre-deployment report

**Item 11.** *(Constructed response)* Using Rico's situation, state (a) what he should have completed before configuring Active Directory, and (b) what he should do now about the boot error before continuing.

**Item 12.** Rico claims: "The operating system installed successfully, so this server is already set up — checking the boot sequence and connectivity is a waste of time." Which evaluation is correct?
A. The claim is correct; a successful installation completes server setup
B. The claim is correct; function checks are only for old servers
C. The claim is wrong only because no report has been printed yet
D. The claim is wrong; installation alone is not setup — normal functions must be checked first, and setup still requires user access, configured services, and testing

---

# WEEK 8 — Setting Up User Access (TR Element 1)

## UNIT 3 — User Accounts for the Barangay Hall

A barangay hall is setting up its first server. The administrator will create user folders and access levels for the staff, based on the server NOS features, the office's network access policies, and what each user needs for their work:

| User | Job | Access needed |
|---|---|---|
| Mrs. Cruz | Treasurer | Finance folder — can edit |
| Mr. Santos | Records clerk | Records folder — can view |
| Barangay Captain | Office head | All office folders |
| Guest account | Visitors | Public announcements folder — view only |

**Item 13.** Element 1 of the SUCS unit (ELC724333), which this setup belongs to, requires the technician to —
A. set up user access
B. maintain and repair computer networks
C. install computer hardware components
D. terminate network cables

**Item 14.** In accordance with criterion 1.1, each user folder in the barangay server is created based on —
A. the personal preference of the user
B. NOS features
C. the size of the user's monitor
D. the brand of the network printer

**Item 15.** The access levels for Mrs. Cruz, Mr. Santos, and the other users must be configured in accordance with —
A. NOS features and established network access policies and end-user requirements
B. whoever requests access first
C. what is most convenient for the administrator
D. the alphabetical order of user names

**Item 16.** *(Complex multiple choice)* Judge each statement about setting up user access. Write **True** or **False** for each.
a. Access levels should follow the established network access policies. _____
b. Least privilege means giving all users administrator rights. _____
c. A security check verifies that the access setup follows the policies and requirements. _____
d. Access levels may be decided purely by the administrator's convenience. _____

**Item 17.** In the barangay setup, a user's "access level" refers to —
A. the floor of the building where the user works
B. the degree of permission the user has over network resources, such as view-only or can-edit
C. the typing speed required of the user
D. the number of computers the user owns

**Item 18.** After the folders and access levels are set, a security check is performed (criterion 1.3) in order to —
A. make the internet connection faster
B. install pending operating system updates
C. verify that the access setup is secure and follows the policies and requirements
D. format the server's storage drives

## UNIT 4 — The Cooperative Office Setup

A farmers' cooperative has just had its server installed. The administrator created the user folders. The cooperative's accountant needs the payroll folder for her work, but she must not open the members' confidential loan folder. The office manager asks the administrator for administrator access "for convenience," although the cooperative's access policy gives managers standard user access only. During the security check, the administrator also discovers that the guest account can open the restricted loan folder.

**Item 19.** In situations like the cooperative's, end-user requirements are used mainly to determine —
A. what access each user should be given
B. the correct length of network cables
C. the room temperature of the server area
D. the color scheme of the server interface

**Item 20.** Which configuration correctly handles the accountant's access?
A. Give the accountant access to the payroll folder only, following the access policy
B. Give the accountant full access to all shared folders
C. Give the accountant administrator rights to avoid errors
D. Remove the accountant's access to every folder

**Item 21.** The administrator has just created the user folders. Following Element 1, what must be done next?
A. Install the web service and populate the database
B. Configure the user access levels per NOS features and policies, then perform a security check
C. Write the pre-deployment report immediately
D. Test printing from all client computers

**Item 22.** How should the administrator respond to the office manager's request for administrator access "for convenience"?
A. Grant administrator access since the manager asked politely
B. Share the administrator password with the manager
C. Follow the established network access policy rather than convenience
D. Disable the policy for management staff

**Item 23.** *(Constructed response)* The security check shows the guest account can open the restricted loan folder. State the corrective action the administrator must take, and the follow-up check that must be done afterward.

**Item 24.** An administrator in another office gives ALL users full control of every shared folder "so nobody will complain about access denied." Evaluate this decision.
A. It is good practice because fewer complaints mean better service
B. It is acceptable as long as user passwords are strong
C. It is required by NOS features for shared folders
D. It is poor practice because it violates access policies and least privilege, exposing confidential data

---

# WEEK 9 — Configuring Network Services I: AD DS, DNS, DHCP (TR Element 2)

## UNIT 5 — Planning the Internet Café Network

An internet café with 30 client PCs is installing a server. The owner gave the technician this list of requirements. Under criterion 2.3, the services to be configured must first be confirmed against user and system requirements like these:

| Requirement | What the café needs |
|---|---|
| Addressing | Every PC gets its IP address automatically when it starts |
| Finding the server | PCs can open the server using its name, not only its number |
| Accounts | One central logon, so a customer account works on any PC |
| Internet access | PCs can reach the router to go online |

**Item 25.** Criterion 2.3 requires the technician, before configuring, to —
A. confirm the network services against user and system requirements
B. install every role available on the server
C. delete all old user accounts
D. restart every client computer in the café

**Item 26.** The requirement "every PC gets its IP address automatically" is answered by which service?
A. DNS
B. DHCP
C. IIS
D. Print services

**Item 27.** The requirement "PCs can open the server using its name" is answered by which service?
A. DHCP
B. File services
C. DNS
D. Remote Desktop Services

**Item 28.** If the café's server hands out addresses from 192.168.1.100 to 192.168.1.130, that set of addresses is called the DHCP —
A. scope
B. gateway
C. domain
D. lease table password

**Item 29.** *(Complex multiple choice)* Judge each statement about DHCP options. Write **True** or **False** for each.
a. DHCP can give client computers the address of the default gateway. _____
b. DHCP can give client computers the address of a DNS server. _____
c. An IP address from DHCP is owned permanently by the client. _____
d. All clients on the network receive the same IP address. _____

**Item 30.** The requirement "one central logon, so an account works on any PC" is answered by setting up —
A. automatic IP assignment only
B. a domain controller with Active Directory Domain Services, which centrally manages user accounts, computers, and logons
C. web hosting for the café's page
D. backup copies of files only

## UNIT 6 — Monday Morning Problems

On Monday, the café technician finds these reports and the café's IP plan:

| Report / Plan | Detail |
|---|---|
| Problem 1 | PCs 21–30 display 169.254.x.x addresses and cannot reach the server |
| Problem 2 | Typing the name "SERVER1" fails, but typing 192.168.10.5 works |
| Server (also the DNS server) | 192.168.10.5 |
| Router / default gateway | 192.168.10.1 |
| Client PCs | 30 units |

**Item 31.** *(Complex multiple choice)* Judge each statement about DHCP addressing. Write **True** or **False** for each.
a. An address given by DHCP is leased to the client for a period of time. _____
b. A 169.254.x.x address is a normal address handed out by the café's DHCP server. _____
c. If the DHCP service stops or its scope runs out, new clients may fail to get a proper address. _____
d. Each user personally chooses the address that DHCP will give. _____

**Item 32.** Problem 2 — the name "SERVER1" fails but its IP address works — points to a problem with which service?
A. DNS, because name resolution is failing
B. DHCP, because the scope is too small
C. Print services, because the queue is full
D. File services, because the folder is not shared

**Item 33.** Problem 1 — PCs showing 169.254.x.x (APIPA) addresses — requires checking which service FIRST?
A. IIS web service
B. DHCP — its scope may be exhausted or the service may be stopped
C. The DNS zone's display settings
D. The domain password policy

**Item 34.** *(Constructed response)* Using the IP plan in this unit, complete the DHCP configuration the technician should set on the server:
Scope: __________ to __________ · Default gateway: __________ · DNS server: __________

**Item 35.** *(Constructed response)* The café owner wants customer accounts to be managed in one place and to work on any of the 30 PCs. Name the server role/service to set up, and state what must be done to the client PCs.

**Item 36.** A technician plans to install every server role available "so nothing will be missing later," without confirming the services against the café's requirements. Evaluate this plan.
A. It is good practice; more roles always make a better server
B. It is required by the Training Regulations for COC 3
C. It is poor practice; services must be confirmed against user and system requirements first, and unneeded roles waste resources and add security risk
D. It is acceptable because the server is newly installed

---

# WEEK 10 — Configuring Network Services II: File, Print, Web, Remote Access (TR Element 2)

## UNIT 7 — Services for a Small Business Office

A small trading business asked its technician to set up the following on its server:

| Need | Detail |
|---|---|
| Files | Staff save work files in one central place on the server |
| Printing | All staff print through one office printer |
| Website | The company website is hosted on its own server |
| Records application | The bookkeeping program keeps its records in a server database |
| Owner's access | The owner checks and manages the server from home |

**Item 37.** The "Files" need is answered by which server service?
A. Automatic IP assignment
B. File and storage services, for centralized storing and sharing of files
C. Name resolution
D. Remote desktop access

**Item 38.** The "Printing" need is answered by which server service?
A. Print services, so users print through printers shared and managed by the server
B. IP address leasing for printers
C. Website hosting
D. Domain creation

**Item 39.** The "Website" need is answered by installing which service on the Windows server?
A. DHCP
B. Active Directory password policy
C. IIS, which provides web services such as hosting a website or web application
D. Cable testing tools

**Item 40.** The "Owner's access" need is answered by which service?
A. Remote Desktop Services, letting authorized users access the server remotely
B. Automatic printing
C. Name resolution
D. Virus scanning

**Item 41.** *(Complex multiple choice)* Judge each statement. Write **True** or **False** for each.
a. A database service stores, organizes, and manages data used by applications. _____
b. A proxy server is the service that assigns IP addresses to clients. _____
c. A proxy server acts as an intermediary that forwards client requests to other servers or the internet. _____
d. A database service resolves names into IP addresses. _____

**Item 42.** In the business setup, the bookkeeping program's records are kept by which service?
A. A print service
B. A database service
C. A DHCP service
D. A proxy service for cables

**Item 43.** After all these services are configured, criterion 2.4 requires the technician to —
A. check the operation of the network services
B. declare the deployment complete right away
C. remove all user accounts from the server
D. skip testing if the installation had no errors

## UNIT 8 — Requests at the School Office

A school server has just been configured. Three requests arrive on the same day: (1) teachers must save class records on the server and open them from any classroom computer; (2) the library wants all its computers to print to one printer, with jobs managed in a central queue on the server; (3) the school's web service, checked after configuration, does not respond. The ICT coordinator is also assigned in another building and needs to manage the server without walking to the server room each time.

**Item 44.** Request (1), the teachers' class records, is answered by which setup?
A. Configure IIS and publish the records as a website
B. Extend the DHCP scope to include the classrooms
C. Configure file and storage services with shared folders and proper access levels
D. Install a proxy server for the teachers

**Item 45.** Request (2), the library's printing, is answered by which setup?
A. Configure print services on the server and share the printer
B. Create a DNS record for the printer only
C. Install AD DS and nothing else
D. Add a database service for the print jobs

**Item 46.** Request (3) — the web service does not respond when its operation is checked. Following established procedures, the technician should —
A. delete all configured roles and start over without checking
B. tell users to simply stop using the web service
C. skip the documentation and move to another task
D. check the operation of the service and respond to the unplanned condition following established procedures

**Item 47.** *(Constructed response)* Name the service the ICT coordinator should enable so she can manage the server from the other building, and state in one sentence what it allows her to do.

**Item 48.** A trainee says: "We already created a shared folder, so we already have a file server — permissions and checking who can open it are unnecessary." Evaluate this claim.
A. The claim is correct; sharing a folder is the complete file service setup
B. The claim is correct if the shared folder is large enough
C. The claim is wrong only because the folder was given a poor name
D. The claim is wrong; a shared folder alone is not a proper file service — access levels per policy and an operation and security check are still required

---

# WEEK 11 — Testing, Documentation and Pre-Deployment (TR Element 3)

## UNIT 9 — Testing Week

Before the school's new server is opened for use, the ICT team prepared this test plan, following the Self-Assessment Guide for COC 3:

| Planned test | Procedure |
|---|---|
| Test 1 | Send a ping to the server |
| Test 2 | Log in from a client PC as a student user, open the shared folder, and save a file |
| Test 3 | Print a test page through the shared printer |
| Test 4 | As a regular user, try to open a restricted folder |

**Item 49.** Based on the Self-Assessment Guide for COC 3, the network is considered tested through —
A. file and printer sharing, with a client actually using the shared services
B. a single ping sent to the server
C. watching the server's indicator lights
D. restarting the server and waiting for the desktop

**Item 50.** Pre-deployment procedures under criterion 3.1 include —
A. waiting for users to report problems first
B. installing the application and populating the database before users depend on the server
C. removing the security check to speed up deployment
D. deleting setup reports after deployment

**Item 51.** The operation and security check under criterion 3.2 is performed in accordance with —
A. the administrator's personal guess
B. the hardware vendor's advertisement
C. whichever method is fastest
D. end-user requirements

**Item 52.** *(Complex multiple choice)* Judge each statement. Write **True** or **False** for each.
a. Reports on the setup must be prepared and completed in accordance with enterprise policies. _____
b. Good documentation can replace actual testing of the network. _____
c. An experienced worker may skip the COC 3 assessment through the portfolio route. _____
d. Pre-deployment includes installing the application and populating the database. _____

**Item 53.** Proper documentation of the server setup serves as —
A. decoration for the server room
B. a substitute for actual testing
C. evidence of the work performed and a reference for future maintenance
D. a printed list of user passwords

**Item 54.** *(Complex multiple choice)* Judge each statement about the test plan. Write **True** or **False** for each.
a. Test 2 verifies that a real user can use shared files according to their access level. _____
b. Test 1 alone (a successful ping) proves that users can open shared folders. _____
c. Test 3 is part of testing the network through printer sharing. _____
d. Testing done only at the server console is enough for deployment. _____

## UNIT 10 — Opening Day Readiness

The school will open the server for regular use next week. The grades application still has to be deployed on it. During the final tests, the team found that a regular user account could open the restricted payroll folder. The administrator says testing is already complete because "the server answered the ping." Separately, a candidate for the TESDA assessment who has five years of server work experience says his portfolio should exempt him from the COC 3 assessment.

**Item 55.** Which statement about the COC 3 assessment is correct under TESDA TR §4.3?
A. Any worker with experience is automatically exempt from COC 3
B. A portfolio alone always replaces the COC 3 assessment
C. Only beginners are required to take the COC 3 assessment
D. COC 3 must be taken by everyone; the portfolio route applies only to COC 1, 2 and 4 for candidates with a prior CHS NC/COC and at least three years of related experience

**Item 56.** *(Constructed response)* Write the correct pre-deployment sequence for the grades application: state the two things that must be done with the application and its data first, and the check that follows before opening day.

**Item 57.** *(Constructed response)* Describe a correct test, done from a client PC, that proves the shared services work for a regular user before deployment. Name the user type to log in as and at least two things that user must successfully do.

**Item 58.** The final tests found that a regular user can open the restricted payroll folder. What must be done before deployment?
A. Deploy anyway because the testing phase is finished
B. Correct the access level, repeat the security check, and document the result in the report
C. Remove the payroll folder from the server permanently
D. Grant payroll access to all users so the setup is consistent

**Item 59.** Evaluate the administrator's statement: "The server answered my ping, so testing is complete and we can deploy."
A. It is complete; ping is the required test for deployment
B. It is complete if the ping replies were fast
C. It is incomplete only because no report has been printed yet
D. It is incomplete; testing must be done through file and printer sharing with a client actually using the services — a ping only proves connectivity

**Item 60.** *(Constructed response)* Evaluate the candidate's claim that his portfolio and five years of experience exempt him from the COC 3 assessment. State the correct rule under TESDA TR §4.3.

---

# ANSWER KEY, SCORING GUIDES, AND RATIONALES

**Quick key (standard MC):** 1-B · 3-A · 5-B · 6-A · 7-B · 8-B · 9-C · 10-A · 12-D · 13-A · 14-B · 15-A · 17-B · 18-C · 19-A · 20-A · 21-B · 22-C · 24-D · 25-A · 26-B · 27-C · 28-A · 30-B · 32-A · 33-B · 36-C · 37-B · 38-A · 39-C · 40-A · 42-B · 43-A · 44-C · 45-A · 46-D · 48-D · 49-A · 50-B · 51-D · 53-C · 55-D · 58-B · 59-D
**Complex MC keys:** 2: a-T, b-F, c-T, d-F · 4: a-T, b-T, c-F, d-F · 16: a-T, b-F, c-T, d-F · 29: a-T, b-T, c-F, d-F · 31: a-T, b-F, c-T, d-F · 41: a-T, b-F, c-T, d-F · 52: a-T, b-F, c-F, d-T · 54: a-T, b-F, c-T, d-F
**Constructed response:** items 11, 23, 34, 35, 47, 56, 57, 60 — see scoring guides below.

**Process tags used:** Applying = explain/apply a procedure · Analyzing = interpret data or evidence · Evaluating = evaluate a design or decision.

---

**Item 1** — Unit 1 · Week 7 · LOTS · Applying · **Key: B.** NOS = Network Operating System, the server software Marites installed. *(W7 · LOTS)*
**Item 2** — Unit 1 · Week 7 · LOTS · Applying · **Key: a-T, b-F, c-T, d-F.** A server NOS serves many clients and provides services/logons; it is not single-desktop software and does support user accounts. *(W7 · LOTS)*
**Item 3** — Unit 1 · Week 7 · LOTS · Applying · **Key: A.** TR criterion 2.1 makes checking the server's normal functions the gate before any configuration. *(W7 · LOTS)*
**Item 4** — Unit 1 · Week 7 · LOTS · Applying · **Key: a-T, b-T, c-F, d-F.** Normal functions = clean boot + network communication; no-reply means connectivity failed, and roles come only after the check. *(W7 · LOTS)*
**Item 5** — Unit 1 · Week 7 · LOTS · Analyzing · **Key: B.** The checklist's "no reply received" is the evidence that connectivity failed; the boot passed (A), the cable is only physically connected (C), and the outdated module is a separate issue (D). *(W7 · LOTS)*
**Item 6** — Unit 1 · Week 7 · LOTS · Applying · **Key: A.** Criterion 2.2: required modules/add-ons are installed/updated following NOS procedures. *(W7 · LOTS)*
**Item 7** — Unit 2 · Week 7 · LOTS · Applying · **Key: B.** "No error on boot sequence" means the server starts completely without boot errors. *(W7 · LOTS)*
**Item 8** — Unit 2 · Week 7 · LOTS · Applying · **Key: B.** The first verification after OS installation is the normal-functions check (clean boot + connectivity), before any role or folder exists. *(W7 · LOTS)*
**Item 9** — Unit 2 · Week 7 · MOTS · Applying · **Key: C.** Rico skipped the 2.1 gate; checking normal functions must precede role configuration. Distractors: folders (A) belong to Element 1, later; more roles (B) compound the fault; sharing (D) is a service, also later. *(W7 · MOTS)*
**Item 10** — Unit 2 · Week 7 · MOTS · Analyzing · **Key: A.** A server that cannot communicate has not passed normal functions, so no service (DHCP included) may be configured yet. Distractors proceed with configuration (B, C) or paperwork (D) while the gate condition is unmet. *(W7 · MOTS)*
**Item 11** — Unit 2 · Week 7 · MOTS · Applying · **Constructed response.** *Full credit:* states (a) the normal-functions check — boot with no errors AND network connectivity — must be completed before configuring AD DS, and (b) Rico must stop, resolve the boot error, and re-verify normal functions before continuing. *Partial credit:* only one of (a)/(b) correct, or the check named without both parts (boot + connectivity). *No credit:* suggests adding roles, reinstalling without checking, or ignoring the error. *(W7 · MOTS)*
**Item 12** — Unit 2 · Week 7 · HOTS · Evaluating · **Key: D.** Installation alone is not server setup (misconception 1); setup = normal-functions check + user access + services + testing. Distractors accept the claim (A, B) or reduce the error to paperwork (C). *(W7 · HOTS)*
**Item 13** — Unit 3 · Week 8 · LOTS · Applying · **Key: A.** Element 1 of ELC724333 is "Set up user access." *(W8 · LOTS)*
**Item 14** — Unit 3 · Week 8 · LOTS · Applying · **Key: B.** Criterion 1.1: the user folder is created in accordance with NOS features. *(W8 · LOTS)*
**Item 15** — Unit 3 · Week 8 · LOTS · Applying · **Key: A.** Criterion 1.2 ties access levels to NOS features AND established network access policies/end-user requirements — never to convenience or request order. *(W8 · LOTS)*
**Item 16** — Unit 3 · Week 8 · LOTS · Applying · **Key: a-T, b-F, c-T, d-F.** Policies govern access; least privilege is the opposite of universal admin rights; the 1.3 security check verifies policy compliance. *(W8 · LOTS)*
**Item 17** — Unit 3 · Week 8 · LOTS · Applying · **Key: B.** Access level = degree of permission over resources (e.g., the table's view-only vs. can-edit). *(W8 · LOTS)*
**Item 18** — Unit 3 · Week 8 · LOTS · Applying · **Key: C.** Criterion 1.3's security check verifies the setup is secure and policy-compliant. *(W8 · LOTS)*
**Item 19** — Unit 4 · Week 8 · LOTS · Applying · **Key: A.** End-user requirements determine what access each user should be given (criterion 1.2). *(W8 · LOTS)*
**Item 20** — Unit 4 · Week 8 · MOTS · Applying · **Key: A.** The accountant gets the payroll folder only, per policy and least privilege. Distractors over-grant (B, C) or remove needed access entirely (D). *(W8 · MOTS)*
**Item 21** — Unit 4 · Week 8 · MOTS · Applying · **Key: B.** Element 1 sequence: folders (1.1) → access levels (1.2) → security check (1.3). Distractors jump to Element 2/3 work (A, C, D). *(W8 · MOTS)*
**Item 22** — Unit 4 · Week 8 · MOTS · Applying · **Key: C.** Access follows the established policy, not convenience. Distractors grant the request (A), share the admin password (B), or void the policy (D). *(W8 · MOTS)*
**Item 23** — Unit 4 · Week 8 · MOTS · Applying · **Constructed response.** *Full credit:* corrective action = remove/correct the guest account's access to the restricted loan folder so it matches policy (guest limited to public announcements, view only), AND follow-up = repeat the security check to confirm the folder is no longer accessible to unauthorized accounts. *Partial credit:* correction stated without the re-check, or vice versa. *No credit:* deleting the folder, granting everyone equal access, or ignoring the finding. *(W8 · MOTS)*
**Item 24** — Unit 4 · Week 8 · HOTS · Evaluating · **Key: D.** Universal full control violates access policy and least privilege and exposes confidential data. Distractors judge by complaint count (A), password strength (B), or a nonexistent NOS requirement (C). *(W8 · HOTS)*
**Item 25** — Unit 5 · Week 9 · LOTS · Applying · **Key: A.** Criterion 2.3: services are confirmed against user/system requirements before configuration. *(W9 · LOTS)*
**Item 26** — Unit 5 · Week 9 · LOTS · Applying · **Key: B.** DHCP automatically assigns IP addresses; DNS (A) resolves names — the two are not the same service (misconception 2). *(W9 · LOTS)*
**Item 27** — Unit 5 · Week 9 · LOTS · Applying · **Key: C.** DNS resolves names to IP addresses, letting PCs open the server by name. *(W9 · LOTS)*
**Item 28** — Unit 5 · Week 9 · LOTS · Applying · **Key: A.** The range of addresses DHCP can hand out is its scope. *(W9 · LOTS)*
**Item 29** — Unit 5 · Week 9 · LOTS · Applying · **Key: a-T, b-T, c-F, d-F.** DHCP options include gateway and DNS addresses; leases are temporary and each client gets a distinct address. *(W9 · LOTS)*
**Item 30** — Unit 5 · Week 9 · LOTS · Applying · **Key: B.** AD DS on a domain controller centrally manages accounts/computers/logons — the "one central logon" requirement. *(W9 · LOTS)*
**Item 31** — Unit 6 · Week 9 · LOTS · Applying · **Key: a-T, b-F, c-T, d-F.** Leases are time-bound; 169.254.x.x is APIPA (self-assigned when DHCP fails), not a DHCP lease; a stopped/exhausted DHCP leaves new clients without proper addresses. *(W9 · LOTS)*
**Item 32** — Unit 6 · Week 9 · MOTS · Analyzing · **Key: A.** Name fails while IP works = name resolution (DNS) failure. Distractors blame addressing supply (B), printing (C), or sharing (D), none of which affect name lookup. *(W9 · MOTS)*
**Item 33** — Unit 6 · Week 9 · MOTS · Analyzing · **Key: B.** APIPA addresses mean clients got nothing from DHCP — check the DHCP service/scope first. Distractors (IIS, DNS display, password policy) do not issue addresses. *(W9 · MOTS)*
**Item 34** — Unit 6 · Week 9 · MOTS · Applying · **Constructed response.** *Full credit:* Scope = any range inside 192.168.10.x that covers 30 clients and excludes the gateway (.1) and the server (.5) — e.g., 192.168.10.100 to 192.168.10.150; Default gateway = 192.168.10.1; DNS server = 192.168.10.5. *Partial credit:* gateway and DNS correct but scope too small, overlapping .1/.5, or in the wrong subnet (or the reverse). *No credit:* gateway/DNS values not matching the IP plan. *(W9 · MOTS)*
**Item 35** — Unit 6 · Week 9 · MOTS · Applying · **Constructed response.** *Full credit:* set up a domain controller with Active Directory Domain Services AND join the 30 client PCs to the domain, so accounts are created/managed centrally and work on any PC. *Partial credit:* AD DS/domain named without joining the clients (or vice versa). *No credit:* local accounts per PC, DHCP reservations, or a shared folder. *(W9 · MOTS)*
**Item 36** — Unit 6 · Week 9 · HOTS · Evaluating · **Key: C.** Installing every role (misconception 4) ignores criterion 2.3's confirm-against-requirements step and adds waste and security risk. Distractors praise the plan (A), invent a TR requirement (B), or excuse it because the server is new (D). *(W9 · HOTS)*
**Item 37** — Unit 7 · Week 10 · LOTS · Applying · **Key: B.** File and storage services provide centralized file storage and sharing (criterion 2.5.2 content). *(W10 · LOTS)*
**Item 38** — Unit 7 · Week 10 · LOTS · Applying · **Key: A.** Print services let users print through server-shared, server-managed printers (2.5.3 content). *(W10 · LOTS)*
**Item 39** — Unit 7 · Week 10 · LOTS · Applying · **Key: C.** IIS provides web services — hosting websites/web applications (2.5.1 content). *(W10 · LOTS)*
**Item 40** — Unit 7 · Week 10 · LOTS · Applying · **Key: A.** Remote Desktop Services provide remote access to the server/desktop. *(W10 · LOTS)*
**Item 41** — Unit 7 · Week 10 · LOTS · Applying · **Key: a-T, b-F, c-T, d-F.** Database service = data storage/management for applications; proxy = intermediary forwarding requests; neither assigns IPs (DHCP) nor resolves names (DNS). Knowledge-level only, per the TR range list. *(W10 · LOTS)*
**Item 42** — Unit 7 · Week 10 · LOTS · Applying · **Key: B.** Application records are kept by a database service. *(W10 · LOTS)*
**Item 43** — Unit 7 · Week 10 · LOTS · Applying · **Key: A.** Criterion 2.4: the operation of network services is checked after configuration. *(W10 · LOTS)*
**Item 44** — Unit 8 · Week 10 · MOTS · Applying · **Key: C.** Records accessible from any classroom = file/storage services with shared folders and proper access levels. Distractors misuse IIS (A), DHCP (B), or a proxy (D); a bare shared folder without access levels is also insufficient (misconception 3). *(W10 · MOTS)*
**Item 45** — Unit 8 · Week 10 · MOTS · Applying · **Key: A.** A central print queue = print services with the printer shared from the server. Distractors (DNS record, AD DS alone, database) do not manage printing. *(W10 · MOTS)*
**Item 46** — Unit 8 · Week 10 · MOTS · Analyzing · **Key: D.** Criterion 2.4/2.5: check the service's operation and respond to unplanned events per established procedures. Distractors abandon the service (A, B) or the documentation duty (C). *(W10 · MOTS)*
**Item 47** — Unit 8 · Week 10 · MOTS · Applying · **Constructed response.** *Full credit:* names Remote Desktop Services / remote access AND states it lets her connect to and manage the server (its desktop/administration) from another location/building without being physically at the server. *Partial credit:* service named without the function, or function described without the service. *No credit:* print, file, or DHCP services. *(W10 · MOTS)*
**Item 48** — Unit 8 · Week 10 · HOTS · Evaluating · **Key: D.** A shared folder alone is not a file server setup (misconception 3); access levels per policy and the operation/security check are required. Distractors accept the claim (A, B) or fault only the folder name (C). *(W10 · HOTS)*
**Item 49** — Unit 9 · Week 11 · LOTS · Applying · **Key: A.** The SAG's merged Element 3 line: the network is tested through file and printer sharing — a client actually using the services, not a ping (misconception 5). *(W11 · LOTS)*
**Item 50** — Unit 9 · Week 11 · LOTS · Applying · **Key: B.** Criterion 3.1: pre-deployment = install the application + populate the database BEFORE users depend on the server (misconception 6 is option A's wait-for-complaints). *(W11 · LOTS)*
**Item 51** — Unit 9 · Week 11 · LOTS · Applying · **Key: D.** Criterion 3.2: the operation and security check follows end-user requirements. *(W11 · LOTS)*
**Item 52** — Unit 9 · Week 11 · LOTS · Applying · **Key: a-T, b-F, c-F, d-T.** Reports follow enterprise policies (3.3); documentation never replaces testing; TR §4.3 gives COC 3 no portfolio route; 3.1 pre-deployment is as stated. *(W11 · LOTS)*
**Item 53** — Unit 9 · Week 11 · LOTS · Applying · **Key: C.** Documentation is evidence of the work and the maintenance reference — the pre-deployment/deliverable evidence. *(W11 · LOTS)*
**Item 54** — Unit 9 · Week 11 · LOTS · Analyzing · **Key: a-T, b-F, c-T, d-F.** Tests 2–3 are the real file/printer-sharing tests; a ping (Test 1) proves only connectivity, and console-only testing proves nothing about user access. *(W11 · LOTS)*
**Item 55** — Unit 10 · Week 11 · LOTS · Applying · **Key: D.** TR §4.3: COC 3 must be taken by everyone; portfolio applies only to COC 1, 2, 4 with prior CHS NC/COC + 3+ years' related experience (misconception 7). *(W11 · LOTS)*
**Item 56** — Unit 10 · Week 11 · MOTS · Applying · **Constructed response.** *Full credit:* sequence = (1) install the grades application on the server, (2) populate its database, then (3) perform the operation and security check per end-user requirements — all before users depend on the server. *Partial credit:* install + populate named without the follow-up check, or correct elements in wrong order. *No credit:* letting users in first or skipping the database population. *(W11 · MOTS)*
**Item 57** — Unit 10 · Week 11 · MOTS · Applying · **Constructed response.** *Full credit:* log in from a client PC as a regular/named user (not administrator) and successfully do at least two of: open the shared folder, save/read a file in it, print through the shared printer (bonus correctness: also confirming a restricted folder is denied). *Partial credit:* correct login type but only one successful action, or actions done as administrator. *No credit:* ping-only or server-console-only tests. *(W11 · MOTS)*
**Item 58** — Unit 10 · Week 11 · MOTS · Analyzing · **Key: B.** A failed security finding is corrected, re-checked, and documented before deployment. Distractors deploy anyway (A), destroy the resource (C), or widen the exposure (D). *(W11 · MOTS)*
**Item 59** — Unit 10 · Week 11 · HOTS · Evaluating · **Key: D.** Ping proves connectivity only; deployment testing must be through file and printer sharing with a client actually using the services (misconception 5). Distractors accept ping as sufficient (A, B) or make the report the only gap (C). *(W11 · HOTS)*
**Item 60** — Unit 10 · Week 11 · HOTS · Evaluating · **Constructed response.** *Full credit:* judges the claim WRONG and states the rule — under TR §4.3 the portfolio route does not apply to COC 3 (it covers only COC 1, 2 and 4, for candidates with a prior CHS NC/COC plus 3+ years' related experience), so every candidate, regardless of experience, must undergo the COC 3 assessment. *Partial credit:* claim judged wrong with the rule stated incompletely (e.g., no mention of which COCs portfolio covers or its preconditions). *No credit:* accepts the exemption or invents a different experience threshold. *(W11 · HOTS)*

---

## SOURCES AND SCOPE NOTES

- **Primary source:** TESDA Training Regulations for Computer Systems Servicing NC II, unit **ELC724333 — Set-Up Computer Servers (SUCS)**: Element 1 (1.1 user folder per NOS features; 1.2 access level per NOS features and network access policies/end-user requirements; 1.3 security check), Element 2 (2.1 normal functions checked — clean boot, network connectivity — before configuration; 2.2 modules/add-ons per NOS procedures; 2.3 services confirmed against user/system requirements; 2.4 operation of services checked; 2.5 responding to unplanned events), Element 3 (3.1 pre-deployment procedures; 3.2 operation and security check per end-user requirements; 3.3 reports per enterprise policies). The SAG's merged Element 3 wording — testing the network **through file and printer sharing** — is used for Items 49, 54, 57, 59.
- **DNS, DHCP, AD DS, IIS, Remote Desktop Services** are tested fully as DepEd Grade 12 CSS BOW (Weeks 4–8 server block) and TESDA assessment-practical content (the practical requires configuring a DHCP server and the other network services), even though the TR text names them only through its services list — per the teacher's week map for Weeks 9–10.
- **Database services and proxy server** appear in the TR range of variables; they are tested at **knowledge level only** (Items 41, 42) — no item requires building or configuring them, and no item claims the assessment requires building them (misconception 8).
- **Assessment rule (Items 52, 55, 60):** TESDA TR §4.3 — portfolio assessment is available only for COC 1, 2 and 4, and only to candidates with a prior CHS NC II/COC plus at least three years of related experience; **COC 3 must be taken by everyone.**
- **Format note:** PISA-like organization — scenario units with clustered items in three formats (standard MC, complex MC with True/False statement sets, short constructed response with scoring guides). Cognitive levels follow the teacher's standing TOS rule for SHS term exams: 60 items, 60-30-10 (LOTS 36 / MOTS 18 / HOTS 6), 12 items per week.
- School name, section, and teacher name are intentionally left blank for the teacher to complete.
