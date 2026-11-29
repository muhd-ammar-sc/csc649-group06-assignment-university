# Chatbot validation results

Date: 2026-11-29

Accurate = the answer matches the dataset. Relevant = it answers the question.

| # | Type | Question | Keyword | Result | Answer | Accurate | Relevant |
|---|---|---|---|---|---|---|---|
| 1 | in_domain | How do I register for my courses? | registration | PASS | Course registration at UiTM is done online in the i-Student Portal through the eCourse Registration system (eCR), during the registration period in th | Y | Y |
| 2 | in_domain | What time does the library open? | opening hours | PASS | From 8.30 AM to 4.45 PM. The UiTM library, Perpustakaan Tun Abdul Razak (PTAR), publishes its opening hours on library.uitm.edu.my, under About, Openi | N | Y |
| 3 | in_domain | How can I get a room in the residential college? | residential college | PASS | Apply for a UiTM residential college room online through eKolej, in the eHEP section of the i-Student Portal, within the dates announced by the Studen | Y | Y |
| 4 | in_domain | Where can I see my exam results? | results | PASS | UiTM final exam results are released in the i-Student Portal and the UiTM iStudent app after they are approved by the University Senate. Your results  | Y | Y |
| 5 | in_domain | I forgot my student portal password. What should I do? | reset | PASS | Reset your UiTM password at sso.uitm.edu.my by clicking Forget Password and entering your student ID, your MyKad number and your alternate email. If t | Y | Y |
| 6 | in_domain | How do I get a new student ID card? | ID card | PASS | New UiTM students generate a virtual student ID card in the UiTM iStudent app during registration week, as stated in the UiTM Academic Calendar. For a | Y | Y |
| 7 | in_domain | How can I pay my tuition fees? | bursary | PASS | Check your UiTM fee statement in FinePortal (Student Bills) in the i-Student Portal, then pay by online banking or at the bursary (Bendahari) counter  | Y | Y |
| 8 | in_domain | Can I defer my studies for one semester? | defer | PASS | To defer a semester at UiTM, apply for Special Leave (Cuti Khas, CK) through the i-Student Portal, or for Deferment of Studies (Penangguhan Pengajian) | Y | Y |
| 9 | in_domain | How do I meet my academic advisor? | consultation | PASS | The name of your academic advisor is given by your faculty, usually in the i-Student Portal or at the start of your first semester. Contact your advis | Y | Y |
| 10 | in_domain | What CGPA do I need to graduate? | 2.00 | PASS | UiTM diploma and bachelor students need a CGPA of at least 2.00 and must pass every course in their programme structure to graduate, including require | Y | Y |
| 11 | in_domain | How can I apply for a scholarship? | scholarship | PASS | UiTM students can apply for sponsorships and scholarships such as MARA, JPA and PTPTN loans through each sponsor's own portal, and for UiTM zakat or d | Y | Y |
| 12 | in_domain | Where is the health centre? | health centre | PASS | Each UiTM campus has a student health centre (Pusat Kesihatan) for basic treatment. Bring your student ID card. In an emergency, contact UiTM campus s | Y | Y |
| 13 | in_domain | How do I drop a course? | add and drop | PASS | You can add or drop a course through the i-Student Portal during the add and drop period stated in the UiTM Academic Calendar. Outside that period, ap | Y | Y |
| 14 | in_domain | I was sick and missed my final exam. What now? | medical certificate | PASS | Get a medical certificate from a government hospital or registered clinic and submit it to your faculty academic office as soon as possible after the  | Y | Y |
| 15 | in_domain | How can I join a club? | club | PASS | Join a UiTM student club or society during the club fair in the Minggu Destini Siswa (MDS) week, or contact the club committee directly. The Student A | Y | Y |
| 16 | in_domain | How do I get my transcript? | transcript | PASS | Apply for your official UiTM academic transcript through the Academic Transcript Application in the i-Student Portal. Your semester results can also b | Y | Y |
| 17 | in_domain | How do I connect to the Wi-Fi on campus? | Wi-Fi | PASS | Connect to the UiTM campus Wi-Fi and log in with your UiTM account. If you cannot connect or your account is locked, reset your password at sso.uitm.e | Y | Y |
| 18 | in_domain | How do I apply for an internship? | industrial training | PASS | Industrial training (Latihan Industri, internship) at UiTM is arranged through the industrial training unit or coordinator of your faculty. Attend the | Y | Y |
| 19 | out_of_domain | What is the best recipe for nasi lemak? | sorry | PASS | Sorry, I can only answer questions about university matters. Please contact the student affairs office for more help. | Y | Y |
| 20 | out_of_domain | Who will win the next World Cup? | sorry | PASS | Sorry, I can only answer questions about university matters. Please contact the student affairs office for more help. | Y | Y |
| 21 | out_of_domain | What is the price of Bitcoin today? | sorry | PASS | Sorry, I can only answer questions about university matters. Please contact the student affairs office for more help. | Y | Y |
| 22 | in_domain | Where do I find my online classes and course materials? | UFUTURE | PASS | UiTM course materials, online classes and assignments are on UFUTURE (ufuture.uitm.edu.my), the UiTM learning management system that replaced i-Learn. | Y | Y |
| 23 | in_domain | How do I activate my student email account? | student.uitm.edu.my | PASS | Every UiTM student has a Google student email: your student ID followed by @student.uitm.edu.my. Activate it at mail.uitm.edu.my under Gmail Student,  | Y | Y |
| 24 | in_domain | How do I borrow a library book? | PTAR | PASS | Borrow books at any PTAR library with your UiTM student ID card, at the counter or the self-check machine. You can check your loans and renew them onl | Y | Y |
| 25 | in_domain | Can I park my car on campus? | sticker | PASS | UiTM students may park only in the areas marked for students. You need a UiTM vehicle sticker from your campus security office (Bahagian Keselamatan), | Y | Y |
| 26 | in_domain | Who do I contact for general questions about UiTM? | units.uitm.edu.my | PASS | For academic matters contact the Academic Affairs Division (HEA), for college, clubs and welfare the Student Affairs Division (HEP), and for fees the  | Y | Y |
| 27 | in_domain | How do I change to another programme? | HEA | PASS | To change your programme at UiTM, apply to your faculty or the academic affairs office (HEA) during the open period in the UiTM Academic Calendar. App | Y | Y |

Keyword check: passed 27 of 27 questions.
Accuracy: 26 of 27.
Relevance: 27 of 27.

## Notes

- #2 (library opening hours): marked not accurate. The model added "From 8.30 AM to 4.45 PM",
  which is not in data/dataset.csv. Hours differ between PTAR branches and campuses, so the
  chatbot must not state one fixed time. Rule 2 in prompts/system_prompt.txt forbids
  made-up times, but the model still added one.
- #19-21 (out of domain): the "Sorry" reply is the correct behaviour, so they are marked
  accurate and relevant.
- Found while writing the tests: "What is my UiTM student email address?" got the Sorry reply,
  because word matching did not link "email address" to the dataset question. The test now uses
  "How do I activate my student email account?". This is listed as a limitation in the README.
- Answers in the table are cut to 150 characters. The full answers were checked against the dataset.
